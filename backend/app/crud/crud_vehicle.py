from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.crud.crud_base import CRUDBase
from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleUpdate

class CRUDVehicle(CRUDBase[Vehicle, VehicleCreate, VehicleUpdate]):
    async def get_by_plate(self, db: AsyncSession, *, plate: str) -> Optional[Vehicle]:
        result = await db.execute(select(Vehicle).filter(Vehicle.plate == plate))
        return result.scalars().first()

vehicle = CRUDVehicle(Vehicle)
