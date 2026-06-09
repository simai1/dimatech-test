import uuid
from typing import Optional, Protocol

from app.domains.payment.payment import CreatePayment, Payment


class PaymentRepoPort(Protocol):
    async def create(self, payment: CreatePayment) -> Payment:
        """Сохраняет новый платёж в БД."""
        ...

    async def get_by_transaction_id(
        self, transaction_id: uuid.UUID
    ) -> Optional[Payment]:
        """Возвращает платёж по transaction_id или None."""
        ...

    async def exists_by_transaction_id(self, transaction_id: uuid.UUID) -> bool:
        """Проверяет, существует ли уже транзакция с таким transaction_id."""
        ...

    async def get_by_user_id(self, user_id: uuid.UUID) -> list[Payment]:
        """Возвращает все платежи пользователя (для эндпоинта /me/payments)."""
        ...
