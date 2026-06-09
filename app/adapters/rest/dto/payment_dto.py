import uuid
from datetime import datetime

from pydantic import BaseModel


class PaymentDto(BaseModel):
    id: uuid.UUID
    transaction_id: uuid.UUID
    account_id: uuid.UUID
    user_id: uuid.UUID
    amount: int
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_domain(cls, payment):
        return cls(
            id=payment.id,
            transaction_id=payment.transaction_id,
            account_id=payment.account_id,
            user_id=payment.user_id,
            amount=payment.amount,
            created_at=payment.created_at,
            updated_at=payment.updated_at,
        )
