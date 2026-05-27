from typing import Optional
from pydantic import BaseModel

class VehicleBase(BaseModel):
    plate: Optional[str] = None
    model: Optional[str] = None
    brand: Optional[str] = None
    year: Optional[int] = None
    color: Optional[str] = None
    is_active: Optional[bool] = True

class VehicleCreate(VehicleBase):
    plate: str
    model: str
    brand: str

class VehicleUpdate(VehicleBase):
    pass

class VehicleInDBBase(VehicleBase):
    id: int

    class Config:
        from_attributes = True

class Vehicle(VehicleInDBBase):
    pass
