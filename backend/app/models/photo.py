from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Photo(Base):
    id = Column(Integer, primary_key=True, index=True)
    checkin_id = Column(Integer, ForeignKey("checkin.id"), nullable=False)
    file_path = Column(String, nullable=False)
    photo_type = Column(String, nullable=False) # e.g. 'departure', 'return', 'damage'
    description = Column(String, nullable=True)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    checkin = relationship("CheckIn", back_populates="photos")
