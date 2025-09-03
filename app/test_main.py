import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models import Consent

client = TestClient(app)

def test_give_consent():
    data = {
        "user_id": "user1",
        "consent_given": True,
        "purpose": "analytics",
        "timestamp": "2025-09-03T12:00:00Z",
        "version": 1
    }
    response = client.post("/consent", json=data)
    assert response.status_code == 200
    assert response.json()["user_id"] == "user1"

def test_get_user_consents():
    response = client.get("/consent/user1")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_revoke_consent():
    response = client.post("/consent/revoke", params={"user_id": "user1", "purpose": "analytics"})
    assert response.status_code == 200
    assert response.json()["message"] == "Consent revoked."
