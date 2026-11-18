import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app.main import app
from app.core.database import Base, engine

client = TestClient(app)

def setup_db():
    Base.metadata.create_all(bind=engine)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"

def test_root():
    res = client.get("/")
    assert res.status_code == 200
    assert res.json()["app"] == "Medtrack API"

def test_otp_and_auth_flow():
    # 1. Send OTP
    res_send = client.post("/api/v1/auth/otp/send", json={"phone": "+237699001122"})
    assert res_send.status_code == 200
    assert res_send.json()["status"] == "success"

    # 2. Verify OTP
    res_verify = client.post("/api/v1/auth/otp/verify", json={"phone": "+237699001122", "code": "123456"})
    assert res_verify.status_code == 200
    token = res_verify.json()["access_token"]
    assert token is not None
    return token

def test_medication_crud_and_drugs():
    # Auth
    res_verify = client.post("/api/v1/auth/otp/verify", json={"phone": "+237699001122", "code": "123456"})
    token = res_verify.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Drug DB Search
    res_search = client.get("/api/v1/drugs/search?q=metformin", headers=headers)
    assert res_search.status_code == 200

    # Create Medication
    res_create = client.post(
        "/api/v1/medications/",
        json={
            "name": "Metformin",
            "generic_name": "Metformin Hydrochloride",
            "strength": "500",
            "unit": "mg",
            "form": "tablet",
            "color_hex": "#2E8B73",
            "notes": "Take with dinner",
        },
        headers=headers,
    )
    assert res_create.status_code == 200
    data = res_create.json()
    assert data["name"] == "Metformin"
    med_id = data["id"]

    # List Medications
    res_list = client.get("/api/v1/medications/", headers=headers)
    assert res_list.status_code == 200
    assert any(m["id"] == med_id for m in res_list.json())

def test_doses_and_ai_assistant():
    res_verify = client.post("/api/v1/auth/otp/verify", json={"phone": "+237699001122", "code": "123456"})
    token = res_verify.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Today Doses
    res_doses = client.get("/api/v1/doses/today", headers=headers)
    assert res_doses.status_code == 200

    # AI Chat
    res_ai = client.post(
        "/api/v1/ai/chat",
        json={"message": "What should I do if I missed a dose of Metformin?"},
        headers=headers,
    )
    assert res_ai.status_code == 200
    assert "reply" in res_ai.json()
    assert len(res_ai.json()["reply"]) > 10

if __name__ == "__main__":
    test_health()
    test_root()
    token = test_otp_and_auth_flow()
    test_medication_crud_and_drugs()
    test_doses_and_ai_assistant()
    print("ALL BACKEND TESTS PASSED SUCCESSFULLY!")
