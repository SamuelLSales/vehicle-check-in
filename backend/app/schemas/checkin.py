from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

class PhotoBase(BaseModel):
    photo_type: str
    description: Optional[str] = None

class PhotoCreate(PhotoBase):
    checkin_id: int
    file_path: str

class Photo(PhotoBase):
    id: int
    checkin_id: int
    file_path: str
    uploaded_at: datetime

    class Config:
        from_attributes = True

class CheckInBase(BaseModel):
    vehicle_id: int
    departure_km: float
    departure_fuel: str
    destination: str
    departure_notes: Optional[str] = None

class CheckInCreate(CheckInBase):
    pass

class CheckInUpdate(BaseModel):
    return_km: float
    return_fuel: str
    return_notes: Optional[str] = None

class CheckInInDBBase(CheckInBase):
    id: int
    driver_id: int
    departure_time: datetime
    return_time: Optional[datetime] = None
    return_km: Optional[float] = None
    return_fuel: Optional[str] = None
    return_notes: Optional[str] = None

    class Config:
        from_attributes = True

class CheckIn(CheckInInDBBase):
    photos: List[Photo] = []
