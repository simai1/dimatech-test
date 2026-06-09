import uuid

from app.adapters.rest.dto.payment_dto import PaymentDto
from app.domains.payment.payment_service_port import PaymentServicePort


class PaymentController:
    def __init__(self, service: PaymentServicePort):
        self.service = service

    async def get_user_payments(self, user_id: uuid.UUID) -> list[PaymentDto]:
        payments = await self.service.get_user_payments(user_id)
        return [PaymentDto.from_domain(p) for p in payments]
