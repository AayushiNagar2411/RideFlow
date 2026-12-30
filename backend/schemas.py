from typing import Literal
from pydantic import BaseModel, ConfigDict


class RideResponse(BaseModel):
    status: Literal["requested", "accepted", "completed", "cancelled"]
    id: int
    pickup: str
    destination: str
    status: str

    model_config = ConfigDict(from_attributes=True)

class RideStatusUpdate(BaseModel):
    status: Literal["requested", "accepted", "completed", "cancelled"]