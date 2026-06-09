import hashlib

from fastapi import APIRouter, Depends

from app.adapters.rest.controllers.webhook_controller import WebhookController
from app.adapters.rest.dto.webhook_dto import (
    GenerateSignatureRequest,
    TransactionWebhookDto,
)
from app.composites.webhook_composite import get_controller as get_webhook_controller

router = APIRouter()


@router.post("/")
async def webhook(
    webhook_dto: TransactionWebhookDto,
    controller: WebhookController = Depends(get_webhook_controller),
):
    return await controller.process_webhook(webhook_dto)


@router.post("/generate-signature")
async def generate_signature(request: GenerateSignatureRequest):
    data = {
        "account_id": str(request.account_id),
        "amount": str(request.amount),
        "transaction_id": str(request.transaction_id),
        "user_id": str(request.user_id),
    }
    sorted_keys = sorted(data.keys())
    raw = "".join(data[key] for key in sorted_keys) + request.secret_key
    signature = hashlib.sha256(raw.encode()).hexdigest()
    return {"signature": signature}
