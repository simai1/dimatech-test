from fastapi import APIRouter

from app.adapters.rest.routers.auth_router import router as auth_router
from app.adapters.rest.routers.user_router import router as user_router

router = APIRouter()

router.include_router(router=user_router, prefix="/users")
router.include_router(router=auth_router, prefix="/auth")
