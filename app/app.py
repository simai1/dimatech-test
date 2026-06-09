from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from pydantic_core import ValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.adapters.rest.routers.base import router
from app.core.db import engine
from app.core.exception_handlers import (
    global_exception_handler,
    http_exception_handler,
    validation_exception_handler,
)
from app.utils.migration import upgrade


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    await upgrade(engine)
    yield
    # shutdown


def create_app():
    app = FastAPI(lifespan=lifespan)

    # routers
    app.include_router(router=router)

    # exceptions
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(ValidationError, validation_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, global_exception_handler)

    return app
