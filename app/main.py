from fastapi import FastAPI, Request, HTTPException
from app.models import Consent
from app.database import add_consent, get_consents, get_all_consents, revoke_consent
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

# Rate Limiting
limiter = Limiter(key_func=get_remote_address)

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
	async def dispatch(self, request, call_next):
		response: Response = await call_next(request)
		response.headers["X-Content-Type-Options"] = "nosniff"
		response.headers["X-Frame-Options"] = "DENY"
		response.headers["X-XSS-Protection"] = "1; mode=block"
		response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains"
		return response

middleware = [
	Middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"]),
	Middleware(SecurityHeadersMiddleware)
]

app = FastAPI(title="Consent Management Microservice", description="Track and manage user consent for data processing.", version="1.0.0", middleware=middleware)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/consent", response_model=Consent)
@limiter.limit("5/minute")
async def give_consent(consent: Consent, request: Request):
	add_consent(consent)
	return consent

@app.get("/consent/{user_id}", response_model=list[Consent])
@limiter.limit("10/minute")
async def get_user_consents(user_id: str, request: Request):
	consents = get_consents(user_id)
	if not consents:
		raise HTTPException(status_code=404, detail="No consents found for user.")
	return consents

@app.get("/consents", response_model=list[Consent])
@limiter.limit("10/minute")
async def get_consents_all(request: Request):
	return get_all_consents()

@app.post("/consent/revoke")
@limiter.limit("5/minute")
async def revoke_user_consent(user_id: str, purpose: str, request: Request):
	revoke_consent(user_id, purpose)
	return {"message": "Consent revoked."}
