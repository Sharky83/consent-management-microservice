from typing import List
from app.models import Consent

# In-memory database substitute
consent_db: List[Consent] = []

def add_consent(consent: Consent):
    consent_db.append(consent)

def get_consents(user_id: str) -> List[Consent]:
    return [c for c in consent_db if c.user_id == user_id]

def get_all_consents() -> List[Consent]:
    return consent_db

def revoke_consent(user_id: str, purpose: str):
    for c in consent_db:
        if c.user_id == user_id and c.purpose == purpose:
            c.consent_given = False
