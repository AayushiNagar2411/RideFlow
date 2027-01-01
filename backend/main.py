from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from fastapi import FastAPI, Depends, status, HTTPException
from database import get_db
from models import Ride, User
from pydantic import BaseModel
from schemas import RideResponse, RideStatusUpdate, UserCreate, UserResponse
from services import is_valid_transition, hash_password

class RideRequest(BaseModel):
    pickup: str
    destination: str

app=FastAPI()

@app.get("/health")

def health_check():
    return{"status":"healthy",
    "project": "RideFlow"}

@app.post(
    "/users/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(user: UserCreate, db: Session = Depends(get_db)):

    # Check whether email already exists
    existing_email = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    # Check whether phone already exists
    existing_phone = db.query(User).filter(
        User.phone == user.phone
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="Phone number already registered"
        )

    # Hash the password
    hashed_password = hash_password(user.password)

    # Create new user
    new_user = User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password_hash=hashed_password
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email or phone number already registered"
        )

    return new_user

@app.post("/rides", response_model=RideResponse, status_code=status.HTTP_201_CREATED)
def create_ride(ride: RideRequest, db: Session = Depends(get_db)):
    new_ride = Ride(
        pickup=ride.pickup,
        destination=ride.destination
    )

    db.add(new_ride)
    db.commit()
    db.refresh(new_ride)

    return {
    "id": new_ride.id,
    "pickup": new_ride.pickup,
    "destination": new_ride.destination,
    "status": new_ride.status
}

@app.get("/rides", response_model=list[RideResponse])
def get_rides(db: Session = Depends(get_db)):
    rides = db.query(Ride).all()

    return rides

@app.get("/rides/{ride_id}", response_model=RideResponse)
def get_ride(ride_id: int, db: Session = Depends(get_db)):
    ride = db.query(Ride).filter(Ride.id == ride_id).first()

    if ride is None:
        raise HTTPException(
            status_code=404,
            detail="Ride not found"
        )

    return ride

@app.patch("/rides/{ride_id}/status", response_model=RideResponse)
def update_ride_status(
    ride_id: int,
    update: RideStatusUpdate,
    db: Session = Depends(get_db)
):
    ride = db.query(Ride).filter(Ride.id == ride_id).first()

    if ride is None:
        raise HTTPException(
            status_code=404,
            detail="Ride not found"
        )

    if not is_valid_transition(ride.status, update.status):
        raise HTTPException(
            status_code=409,
            detail=f"Cannot change ride status from '{ride.status}' to '{update.status}'"
    )

    try:
        ride.status = update.status

        db.commit()
        db.refresh(ride)

        return ride

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Database error while updating ride status"
        )