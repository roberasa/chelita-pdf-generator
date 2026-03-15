from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_document():
    payload = {
        "nombre": "Test",
        "apellido": "User",
        "edad": "30",
        "telefono": "123456",
        "correo": "test@test.com"
    }

    response = client.post("/create", json=payload)

    assert response.status_code == 200
    assert response.json()["success"] is True