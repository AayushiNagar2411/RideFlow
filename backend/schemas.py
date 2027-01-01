from typing import Literal
from pydantic import BaseModel, ConfigDict
from pydantic import EmailStr


class RideResponse(BaseModel):
    status: Literal["requested", "accepted", "completed", "cancelled"]
    id: int
    pickup: str
    destination: str
    status: str

    model_config = ConfigDict(from_attributes=True)

class RideStatusUpdate(BaseModel):
    status: Literal["requested", "accepted", "completed", "cancelled"]

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str

    model_config = ConfigDict(from_attributes=True)