from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.repositories.sqlalchemy.account_repo import AccountRepo
from app.adapters.rest.controllers.account_controller import AccountController
from app.core.db import get_session
from app.domains.account.account_repo_port import AccountRepoPort
from app.domains.account.account_service_port import AccountServicePort
from app.service.account_service import AccountService


async def get_repo(session: AsyncSession = Depends(get_session)):
    return AccountRepo(session)


async def get_service(repo: AccountRepoPort = Depends(get_repo)):
    return AccountService(repo)


async def get_controller(service: AccountServicePort = Depends(get_service)):
    return AccountController(service)
