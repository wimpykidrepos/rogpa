from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health_check_returns_200():
    response = client.get("/health")

    assert response.status_code == 200


def test_health_check_returns_expected_response():
    response = client.get("/health")

    assert response.json() == {
        "status": "healthy",
        "service": "rogpa-api",
    }
