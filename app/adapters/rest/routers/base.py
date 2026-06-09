from fastapi import APIRouter

from app.adapters.rest.routers.user_router import router as user_router

router = APIRouter()

router.include_router(router=user_router, prefix="/users")
