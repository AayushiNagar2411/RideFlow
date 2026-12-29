from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends,status
from database import get_db
from models import Ride
from pydantic import BaseModel
from schemas import RideResponse

class RideRequest(BaseModel):
    pickup: str
    destination: str

app=FastAPI()

@app.get("/health")

def health_check():
    return{"status":"healthy",
    "project": "RideFlow"}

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