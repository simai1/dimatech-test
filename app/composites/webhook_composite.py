from fastapi import Depends

from app.adapters.rest.controllers.webhook_controller import WebhookController
from app.composites.account_composite import get_service as get_account_service
from app.composites.payment_composite import get_service as get_payment_service
from app.domains.account.account_service_port import AccountServicePort
from app.domains.payment.payment_service_port import PaymentServicePort


async def get_controller(
    account_service: AccountServicePort = Depends(get_account_service),
    payment_service: PaymentServicePort = Depends(get_payment_service),
):
    return WebhookController(account_service, payment_service)
