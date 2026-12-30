from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to AutoAnalyst AI"}


def test_health_check():

    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["service"] == "autoanalyst-ai"
    assert "version" in response.json()
