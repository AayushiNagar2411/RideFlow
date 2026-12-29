from sqlalchemy import Column, Integer, String
from database import Base

class Ride(Base):
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True, index=True)
    pickup = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    status = Column(String, default="requested")