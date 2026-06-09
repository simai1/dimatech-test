import uuid

from pydantic import EmailStr
from sqlalchemy import asc, delete, func, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.errors import NotFoundError
from app.domains.user.user import CreateUser, UpdateUser, User
from app.domains.user.user_repo_port import UserRepoPort
from app.models.user import UserModel
from app.utils.hash import hash


class UserRepo(UserRepoPort):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(
        self,
        limit: int | None = None,
        offset: int | None = 0,
        search: str | None = None,
    ) -> list[User]:
        stmt = select(UserModel).order_by(asc(text("full_name")))

        # search
        if search:
            stmt = stmt.where(
                UserModel.full_name.ilike(f"%{search}%"),
            )

        if limit:
            stmt = stmt.limit(limit)
        if offset:
            stmt = stmt.offset(offset)

        result = await self.session.execute(statement=stmt)
        rows = result.scalars().all()

        return [User(**row.as_dict()) for row in rows]

    async def count_all(
        self,
        search: str | None = None,
    ) -> int:
        stmt = select(func.count()).select_from(UserModel)

        # search
        if search:
            stmt = stmt.where(
                UserModel.full_name.ilike(f"%{search}%"),
            )

        result = await self.session.execute(statement=stmt)
        total = result.scalar_one()

        return total

    async def create(self, create_user: CreateUser) -> User:
        user_model = UserModel(
            password_hash=hash(create_user.password),
            **create_user.model_dump(exclude={"password"}),
        )

        self.session.add(user_model)
        await self.session.commit()
        await self.session.refresh(user_model)

        return User(**user_model.as_dict())

    async def update(self, user_id: uuid.UUID, update_user: UpdateUser) -> User:
        user_model = await self.session.get(UserModel, user_id)
        if not user_model:
            raise NotFoundError("user", "id", user_id)

        update_data = update_user.model_dump(exclude_none=True)

        for field, value in update_data.items():
            setattr(user_model, field, value)

        await self.session.commit()
        await self.session.refresh(user_model)

        return User(**user_model.as_dict())

    async def get_one_by_id(self, id: uuid.UUID) -> User | None:
        user_model = await self.session.get(UserModel, id)
        if not user_model:
            return None
        else:
            return User(**user_model.as_dict())

    async def get_one_by_email(self, email: EmailStr) -> User | None:
        stmt = select(UserModel).where(UserModel.email == email)
        result = await self.session.execute(stmt)

        user_model = result.scalar_one_or_none()

        if user_model is not None:
            return User(**user_model.as_dict())
        else:
            return None

    async def delete(self, user_id: uuid.UUID) -> bool:
        stmt = delete(UserModel).where(UserModel.id == user_id)

        result = await self.session.execute(stmt)
        await self.session.commit()

        return result.rowcount > 0  # type: ignore[attr-defined]
