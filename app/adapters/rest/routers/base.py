from fastapi import APIRouter

from app.adapters.rest.routers.auth_router import router as auth_router
from app.adapters.rest.routers.user_router import router as user_router
from app.adapters.rest.routers.webhook_router import router as webhook_router

router = APIRouter()

router.include_router(router=user_router, prefix="/users", tags=["users"])
router.include_router(router=auth_router, prefix="/auth", tags=["auth"])
router.include_router(router=webhook_router, prefix="/webhook", tags=["webhook"])
