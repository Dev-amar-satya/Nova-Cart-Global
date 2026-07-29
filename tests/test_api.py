import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import settings

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_unauthorized_query():
    response = client.post("/api/v1/query", json={"query": "test"})
    assert response.status_code == 403

def test_authorized_health():
    # Health check doesn't require auth in my routes_health.py
    response = client.get("/health")
    assert response.status_code == 200
