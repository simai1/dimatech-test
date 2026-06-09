import uuid

from app.core.errors import NotFoundError
from app.domains.account.account import Account
from app.domains.account.account_repo_port import AccountRepoPort
from app.domains.account.account_service_port import AccountServicePort


class AccountService(AccountServicePort):
    def __init__(self, repo: AccountRepoPort):
        self.repo = repo

    async def get_or_create_account(
        self, account_id: uuid.UUID, user_id: uuid.UUID
    ) -> Account:
        try:
            account = await self.repo.get_by_id(account_id)
        except NotFoundError:
            account = await self.repo.create(user_id, account_id)
        if account.user_id != user_id:
            raise ValueError(f"Account {account_id} belongs to another user")
        return account

    async def add_balance(self, account_id: uuid.UUID, amount: int) -> Account:
        return await self.repo.increase_balance(account_id, amount)

    async def get_user_accounts(self, user_id: uuid.UUID) -> list[Account]:
        return await self.repo.get_by_user_id(user_id)
