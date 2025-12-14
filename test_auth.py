from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register_user():
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "123456"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "testuser@example.com"


def test_login_user():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "123456"
        }
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
