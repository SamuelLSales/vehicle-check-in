from fastapi import APIRouter

from app.api.v1.routers import auth, vehicles, checkins

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(vehicles.router, prefix="/vehicles", tags=["vehicles"])
api_router.include_router(checkins.router, prefix="/checkins", tags=["checkins"])
