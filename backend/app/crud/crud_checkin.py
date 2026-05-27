from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from sqlalchemy import select
from app.crud.crud_base import CRUDBase
from app.models.checkin import CheckIn
from app.models.photo import Photo
from app.schemas.checkin import CheckInCreate, CheckInUpdate, PhotoCreate
from typing import List, Optional

class CRUDCheckIn(CRUDBase[CheckIn, CheckInCreate, CheckInUpdate]):
    async def get_with_photos(self, db: AsyncSession, id: int) -> Optional[CheckIn]:
        result = await db.execute(
            select(CheckIn)
            .options(selectinload(CheckIn.photos))
            .filter(CheckIn.id == id)
        )
        return result.scalars().first()

    async def get_multi_with_photos(self, db: AsyncSession, *, skip: int = 0, limit: int = 100) -> List[CheckIn]:
        result = await db.execute(
            select(CheckIn)
            .options(selectinload(CheckIn.photos))
            .offset(skip)
            .limit(limit)
            .order_by(CheckIn.departure_time.desc())
        )
        return result.scalars().all()

checkin = CRUDCheckIn(CheckIn)

class CRUDPhoto(CRUDBase[Photo, PhotoCreate, PhotoCreate]):
    pass

photo = CRUDPhoto(Photo)
