from pydantic import BaseModel, ConfigDict


class RideResponse(BaseModel):
    id: int
    pickup: str
    destination: str
    status: str

    model_config = ConfigDict(from_attributes=True)