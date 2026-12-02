from fastapi import FastAPI
from pydantic import BaseModel

class RideRequest(BaseModel):
    pickup: str
    destination: str

app=FastAPI()

@app.get("/health")

def health_check():
    return{"status":"healthy",
    "project": "RideFlow"}

@app.post("/rides")
def create_ride(ride: RideRequest):
    return{
        "message":"Ride request received",
        "pickup":ride.pickup,
        "destination":ride.destination
    }