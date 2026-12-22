from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_home():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "Msg" : "Job portal API is running"
    }




def test_register_user():

    response = client.post(
        "/auth/register", 
        json = {
        "name" : "test3",
        "email" : "test3@example.com",
        "password": "a123",
        "role" : "candidate"
        })

    assert response.status_code == 200
    assert response.json()["name"] == "test3"
    assert response.json()["email"] == "test3@example.com"


def test_login_user():

    response = client.post(
        "/auth/login",
        data = {
            "username" : "test3@example.com",
            "password" : "a123"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"  


