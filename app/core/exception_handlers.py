import traceback
from http import HTTPStatus

from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.logger import logger


async def http_exception_handler(request, exc):
    return JSONResponse(
        content={
            "detail": str(exc.detail),
            "error_type": type(exc).__name__,
        },
        status_code=exc.status_code,
    )


async def validation_exception_handler(request, exc):
    return JSONResponse(
        content={
            "detail": str(exc)
            if settings.NODE_ENV != "production"
            else "Invalid request",
            "error_type": type(exc).__name__,
        },
        status_code=HTTPStatus.BAD_REQUEST,
    )


async def global_exception_handler(request, exc: Exception):
    if settings.NODE_ENV != "production":
        logger.debug(f"Unhandled exception: {exc}")
        traceback.print_exc()
        detail = {
            "detail": "Internal Server Error",
            "type": exc.__class__.__name__,
            "message": str(exc),
        }
    else:
        logger.error(f"Unhandled exception: {exc.__class__.__name__}")
        detail = {"detail": "Internal Server Error"}

    return JSONResponse(
        status_code=500,
        content=detail,
    )
