import uuid

from sqlalchemy import desc, select, text, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import NotFoundError
from app.domains.account.account import Account
from app.domains.account.account_repo_port import AccountRepoPort
from app.models.account import AccountModel


class AccountRepo(AccountRepoPort):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, account_id: uuid.UUID) -> Account:
        stmt = select(AccountModel).where(AccountModel.id == account_id)

        result = await self.session.execute(stmt)
        account_model = result.scalar_one_or_none()

        if account_model is None:
            raise NotFoundError("account", "id", account_id)

        return Account(**account_model.as_dict())

    async def get_by_user_id(self, user_id: uuid.UUID) -> list[Account]:
        stmt = (
            select(AccountModel)
            .where(AccountModel.user_id == user_id)
            .order_by(desc(text("created_at")))
        )

        result = await self.session.execute(stmt)
        account_models = result.scalars().all()

        return [Account(**account_model.as_dict()) for account_model in account_models]

    async def create(self, user_id: uuid.UUID, account_id: uuid.UUID) -> Account:
        account_model = AccountModel(id=account_id, user_id=user_id, balance=0)
        self.session.add(account_model)

        await self.session.commit()
        await self.session.refresh(account_model)

        return Account(**account_model.as_dict())

    async def increase_balance(self, account_id: uuid.UUID, amount: int) -> Account:
        stmt = (
            update(AccountModel)
            .where(AccountModel.id == account_id)
            .values(balance=AccountModel.balance + amount)
            .returning(AccountModel)
        )

        result = await self.session.execute(stmt)
        account_model = result.scalar_one_or_none()

        if account_model is None:
            raise NotFoundError("Account", "id", account_id)

        await self.session.commit()

        return Account(**account_model.as_dict())
