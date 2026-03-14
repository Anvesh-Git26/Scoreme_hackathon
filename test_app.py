import pytest
from fastapi.testclient import TestClient
from main import app
from store.memory import clear_all_stores, configs

client = TestClient(app)

@pytest.fixture(autouse=True)
def run_around_tests():
    # Setup
    clear_all_stores()
    yield
    # Teardown
    pass

def test_admin_configure():
    payload = {"policy_text": "We need a loan approval policy"}
    response = client.post("/admin/configure", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["workflow_name"] == "loan_approval_workflow"
    assert "credit_score" in data["fields_to_extract"]
    assert "stages" in data
    assert "loan_approval_workflow" in configs

def test_execute_workflow_success():
    # First configure
    client.post("/admin/configure", json={"policy_text": "loan"})
    
    # Execute
    payload = {
        "workflow_name": "loan_approval_workflow",
        "user_data_text": "My credit score is 750 and my income is 60000"
    }
    headers = {"Idempotency-Key": "key123"}
    response = client.post("/api/execute", json=payload, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "approved"
    assert data["extracted_data"]["credit_score"] == 750
    assert data["evaluation_result"] is True
    assert data["audit_log_entry"] is not None

def test_execute_workflow_idempotency():
    client.post("/admin/configure", json={"policy_text": "loan"})
    
    payload = {
        "workflow_name": "loan_approval_workflow",
        "user_data_text": "My credit score is 500"
    }
    headers = {"Idempotency-Key": "key999"}
    
    # First call
    response1 = client.post("/api/execute", json=payload, headers=headers)
    assert response1.status_code == 200
    assert response1.json()["status"] == "rejected"
    
    # Second call
    response2 = client.post("/api/execute", json=payload, headers=headers)
    assert response2.status_code == 200
    assert response2.json() == response1.json()

if __name__ == "__main__":
    pytest.main(["-v", "test_app.py"])
