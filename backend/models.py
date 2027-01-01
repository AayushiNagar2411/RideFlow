from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)

class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, unique=True, nullable=False)
    vehicle_number = Column(String, unique=True, nullable=False)
    is_available = Column(Boolean, default=False)

class Ride(Base):
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True)

    passenger_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    driver_id = Column(
        Integer,
        ForeignKey("drivers.id"),
        nullable=True
    )

    pickup = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    status = Column(String, default="requested")