import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from main import app
from database import Base, DATABASE_URL, get_db
from models import Ride


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "project": "RideFlow"
    }

def test_create_ride():
    response = client.post(
        "/rides",
        json={
            "pickup": "Delhi",
            "destination": "Noida"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["pickup"] == "Delhi"
    assert data["destination"] == "Noida"
    assert data["status"] == "requested"

def test_get_rides():
    client.post(
        "/rides",
        json={
            "pickup": "Delhi",
            "destination": "Noida"
        }
    )

    response = client.get("/rides")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

def test_get_ride():
    create_response = client.post(
        "/rides",
        json={
            "pickup": "Delhi",
            "destination": "Gurgaon"
        }
    )

    ride_id = create_response.json()["id"]

    response = client.get(f"/rides/{ride_id}")

    assert response.status_code == 200
    assert response.json()["id"] == ride_id
    assert response.json()["pickup"] == "Delhi"
    assert response.json()["destination"] == "Gurgaon"

def test_update_ride_status():
    create_response = client.post(
        "/rides",
        json={
            "pickup": "Delhi",
            "destination": "Noida"
        }
    )

    ride_id = create_response.json()["id"]

    response = client.patch(
        f"/rides/{ride_id}/status",
        json={"status": "accepted"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "accepted"

def test_get_nonexistent_ride():
    response = client.get("/rides/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Ride not found"

def test_invalid_ride_transition():
    create_response = client.post(
        "/rides",
        json={
            "pickup": "Delhi",
            "destination": "Noida"
        }
    )

    ride_id = create_response.json()["id"]

    first_response = client.patch(
        f"/rides/{ride_id}/status",
        json={"status": "accepted"}
    )

    assert first_response.status_code == 200

    response = client.patch(
        f"/rides/{ride_id}/status",
        json={"status": "requested"}
    )

    assert response.status_code == 409

# Create a separate database engine for testing
test_database_url = make_url(DATABASE_URL).set(
    database="rideflow_test"
)

test_engine = create_engine(test_database_url)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)

# Create tables in the test database
Base.metadata.drop_all(bind=test_engine)
Base.metadata.create_all(bind=test_engine)


# Override the application's database dependency
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_test_database():
    db = TestingSessionLocal()

    try:
        db.query(Ride).delete(synchronize_session=False)
        db.commit()
    finally:
        db.close()