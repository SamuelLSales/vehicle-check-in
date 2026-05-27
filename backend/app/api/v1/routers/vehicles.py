from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app import crud
from app.api import deps
from app.schemas.vehicle import Vehicle, VehicleCreate, VehicleUpdate
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[Vehicle])
async def read_vehicles(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve vehicles.
    """
    vehicles = await crud.vehicle.get_multi(db, skip=skip, limit=limit)
    return vehicles

@router.post("/", response_model=Vehicle)
async def create_vehicle(
    *,
    db: AsyncSession = Depends(deps.get_db),
    vehicle_in: VehicleCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new vehicle.
    """
    if not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough privileges")
    vehicle = await crud.vehicle.get_by_plate(db, plate=vehicle_in.plate)
    if vehicle:
        raise HTTPException(
            status_code=400,
            detail="The vehicle with this plate already exists in the system.",
        )
    vehicle = await crud.vehicle.create(db, obj_in=vehicle_in)
    return vehicle
