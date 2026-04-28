"""
Basic API tests
Run with: pytest tests/test_api.py
"""
import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health():
    """Test health check"""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_generate_task_missing_fields():
    """Test generate task with missing fields"""
    response = client.post("/api/generate-task", json={})
    assert response.status_code == 422  # Validation error
