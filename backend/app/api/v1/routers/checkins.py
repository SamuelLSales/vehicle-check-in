from typing import Any, List
import os
import shutil
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from app import crud
from app.api import deps
from app.schemas.checkin import CheckIn, CheckInCreate, CheckInUpdate, Photo
from app.models.user import User
from app.core.config import settings

router = APIRouter()

@router.get("/", response_model=List[CheckIn])
async def read_checkins(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve check-ins.
    """
    checkins = await crud.checkin.get_multi_with_photos(db, skip=skip, limit=limit)
    return checkins

@router.post("/", response_model=CheckIn)
async def create_checkin(
    *,
    db: AsyncSession = Depends(deps.get_db),
    checkin_in: CheckInCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new check-in (departure).
    """
    vehicle = await crud.vehicle.get(db, id=checkin_in.vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
        
    db_obj = crud.checkin.model(
        **checkin_in.model_dump(),
        driver_id=current_user.id
    )
    db.add(db_obj)
    await db.commit()
    await db.refresh(db_obj)
    return db_obj

@router.patch("/{id}/checkout", response_model=CheckIn)
async def update_checkin(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    checkin_in: CheckInUpdate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a check-in (return/checkout).
    """
    checkin = await crud.checkin.get(db, id=id)
    if not checkin:
        raise HTTPException(status_code=404, detail="Check-in not found")
    if checkin.driver_id != current_user.id and not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough privileges")
        
    update_data = checkin_in.model_dump(exclude_unset=True)
    update_data["return_time"] = datetime.utcnow()
    
    checkin = await crud.checkin.update(db, db_obj=checkin, obj_in=update_data)
    return await crud.checkin.get_with_photos(db, id=checkin.id)

@router.post("/{id}/photos", response_model=Photo)
async def upload_photo(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    photo_type: str,
    description: str = None,
    file: UploadFile = File(...),
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Upload a photo for a check-in.
    """
    checkin = await crud.checkin.get(db, id=id)
    if not checkin:
        raise HTTPException(status_code=404, detail="Check-in not found")
        
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    file_ext = os.path.splitext(file.filename)[1]
    file_name = f"checkin_{id}_{photo_type}_{datetime.utcnow().timestamp()}{file_ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, file_name)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    photo_data = {
        "checkin_id": id,
        "file_path": file_path,
        "photo_type": photo_type,
        "description": description
    }
    photo = await crud.photo.create(db, obj_in=crud.photo.model(**photo_data))
    return photo

@router.get("/{id}/pdf")
async def get_checkin_pdf(
    id: int,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_user),
):
    """
    Generate and return PDF report.
    """
    checkin = await crud.checkin.get_with_photos(db, id=id)
    if not checkin:
        raise HTTPException(status_code=404, detail="Check-in not found")
        
    # PDF generation logic to be implemented using reportlab
    return {"message": "PDF generation endpoint (to be implemented)"}
