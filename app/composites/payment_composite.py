from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.repositories.sqlalchemy.payment_repo import PaymentRepo
from app.adapters.rest.controllers.payment_controller import PaymentController
from app.core.db import get_session
from app.domains.payment.payment_repo_port import PaymentRepoPort
from app.domains.payment.payment_service_port import PaymentServicePort
from app.service.payment_service import PaymentService


async def get_repo(session: AsyncSession = Depends(get_session)):
    return PaymentRepo(session)


async def get_service(
    repo: PaymentRepoPort = Depends(get_repo),
):
    return PaymentService(repo)


async def get_controller(service: PaymentServicePort = Depends(get_service)):
    return PaymentController(service)
