from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_token():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "123456"
        }
    )
    return response.json()["access_token"]


def test_add_sweet():
    token = get_token()

    response = client.post(
        "/api/sweets/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "name": "Test Sweet",
            "category": "Test",
            "price": 10,
            "quantity": 5
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Sweet"


def test_get_sweets():
    token = get_token()

    response = client.get(
        "/api/sweets/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)
