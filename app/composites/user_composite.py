from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.repositories.sqlalchemy.user_repo import UserRepo
from app.adapters.rest.controllers.user_controller import UserController
from app.core.db import get_session
from app.domains.user.user_repo_port import UserRepoPort
from app.domains.user.user_service_port import UserServicePort
from app.service.user_service import UserService


async def get_repo(session: AsyncSession = Depends(get_session)):
    return UserRepo(session)


async def get_service(
    repo: UserRepoPort = Depends(get_repo),
):
    return UserService(repo)


async def get_controller(service: UserServicePort = Depends(get_service)):
    return UserController(service)
