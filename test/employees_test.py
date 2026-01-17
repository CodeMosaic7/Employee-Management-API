import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

client = TestClient(app)

# Test 

@pytest.fixture(scope="module", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def get_auth_headers():
    response = client.post(
        "/api/token",
        data={"username": "admin", "password": "admin123"},
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# Tests
def test_create_employee():
    response = client.post(
        "/api/employees/",
        json={
            "name": "John Doe",
            "email": "john@example.com",
            "department": "HR",
            "role": "Manager",
        },
        headers=get_auth_headers(),
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "John Doe"
    assert data["email"] == "john@example.com"


def test_create_duplicate_email():
    response = client.post(
        "/api/employees/",
        json={
            "name": "Jane Doe",
            "email": "john@example.com",  # duplicate
            "department": "Engineering",
            "role": "Developer",
        },
        headers=get_auth_headers(),
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already exists"


def test_list_employees():
    response = client.get(
        "/api/employees/",
        headers=get_auth_headers(),
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


def test_get_employee_success():
    response = client.get(
        "/api/employees/1/",
        headers=get_auth_headers(),
    )

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_employee_not_found():
    response = client.get(
        "/api/employees/999/",
        headers=get_auth_headers(),
    )

    assert response.status_code == 404


def test_update_employee():
    response = client.put(
        "/api/employees/1/",
        json={
            "name": "John Updated",
            "department": "Sales",
        },
        headers=get_auth_headers(),
    )

    assert response.status_code == 200
    assert response.json()["name"] == "John Updated"
    assert response.json()["department"] == "Sales"

def test_delete_employee():
    response = client.delete(
        "/api/employees/1/",
        headers=get_auth_headers(),
    )

    assert response.status_code == 204

def test_delete_employee_not_found():
    response = client.delete(
        "/api/employees/999/",
        headers=get_auth_headers(),
    )

    assert response.status_code == 404
