from pydantic import BaseModel
from typing import Optional

class Consent(BaseModel):
    user_id: str
    consent_given: bool
    purpose: str
    timestamp: Optional[str] = None
    version: Optional[int] = 1
