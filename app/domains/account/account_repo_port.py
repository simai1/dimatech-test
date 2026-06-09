import uuid
from typing import Protocol

from app.domains.account.account import Account


class AccountRepoPort(Protocol):
    async def get_by_id(self, account_id: uuid.UUID) -> Account:
        """Возвращает счёт по его идентификатору или выбрасывает NotFoundError."""
        ...

    async def get_by_user_id(self, user_id: uuid.UUID) -> list[Account]:
        """Возвращает все счета указанного пользователя."""
        ...

    async def create(self, user_id: uuid.UUID, account_id: uuid.UUID) -> Account:
        """Создаёт новый счёт с нулевым балансом для пользователя."""
        ...

    async def increase_balance(self, account_id: uuid.UUID, amount: int) -> Account:
        """Атомарно увеличивает баланс счёта и возвращает обновлённый объект."""
        ...
