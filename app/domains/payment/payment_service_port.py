import uuid
from typing import Protocol

from app.domains.payment.payment import Payment


class PaymentServicePort(Protocol):
    async def create_payment(
        self,
        transaction_id: uuid.UUID,
        account_id: uuid.UUID,
        user_id: uuid.UUID,
        amount: int,
    ) -> Payment:
        """
        Создаёт запись о платеже, если transaction_id уникален.
        Если транзакция уже существует – выбрасывает исключение DuplicateTransactionError.
        """
        ...

    async def get_user_payments(self, user_id: uuid.UUID) -> list[Payment]:
        """Возвращает список платежей пользователя."""
        ...
