from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class CheckIn(Base):
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.id"), nullable=False)
    driver_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    
    # Check-in data (departure)
    departure_time = Column(DateTime(timezone=True), server_default=func.now())
    departure_km = Column(Float, nullable=False)
    departure_fuel = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    departure_notes = Column(Text, nullable=True)
    
    # Check-out data (return)
    return_time = Column(DateTime(timezone=True), nullable=True)
    return_km = Column(Float, nullable=True)
    return_fuel = Column(String, nullable=True)
    return_notes = Column(Text, nullable=True)
    
    # Relations
    vehicle = relationship("Vehicle")
    driver = relationship("User")
    photos = relationship("Photo", back_populates="checkin", cascade="all, delete-orphan")
