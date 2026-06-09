import hashlib

from fastapi import HTTPException, status

from app.adapters.rest.dto.webhook_dto import TransactionWebhookDto
from app.core.config import settings
from app.core.errors import AlreadyUsedError
from app.domains.account.account_service_port import AccountServicePort
from app.domains.payment.payment_service_port import PaymentServicePort


class WebhookController:
    def __init__(
        self, account_service: AccountServicePort, payment_service: PaymentServicePort
    ):
        self.account_service = account_service
        self.payment_service = payment_service

    @staticmethod
    def _verify_signature(data: dict, signature: str) -> bool:
        keys = sorted([k for k in data.keys() if k != "signature"])

        raw = "".join(str(data[k]) for k in keys) + settings.WEBHOOK_SECRET_KEY
        computed = hashlib.sha256(raw.encode()).hexdigest()

        return computed == signature

    async def process_webhook(self, webhook_dto: TransactionWebhookDto) -> dict:
        data = webhook_dto.model_dump()
        if not self._verify_signature(data, data.pop("signature")):
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "Invalid signature")

        await self.account_service.get_or_create_account(
            webhook_dto.account_id, webhook_dto.user_id
        )

        try:
            payment = await self.payment_service.create_payment(
                transaction_id=webhook_dto.transaction_id,
                account_id=webhook_dto.account_id,
                user_id=webhook_dto.user_id,
                amount=webhook_dto.amount,
            )
        except AlreadyUsedError:
            return {"status": "already_processed"}

        await self.account_service.add_balance(
            webhook_dto.account_id, webhook_dto.amount
        )

        return {"status": "ok", "payment_id": str(payment.id)}
