import uuid
from typing import Protocol

from app.domains.account.account import Account


class AccountServicePort(Protocol):
    async def get_or_create_account(
        self, account_id: uuid.UUID, user_id: uuid.UUID
    ) -> Account:
        """Возвращает счёт по ID или создаёт новый с нулевым балансом, если его нет."""
        ...

    async def add_balance(self, account_id: uuid.UUID, amount: int) -> Account:
        """Атомарно увеличивает баланс счёта на указанную сумму."""
        ...

    async def get_user_accounts(self, user_id: uuid.UUID) -> list[Account]:
        """Возвращает все счета пользователя."""
        ...
