import uuid
from typing import Protocol

from pydantic import EmailStr

from app.domains.user.user import CreateUser, UpdateUser, User


class UserRepoPort(Protocol):
    async def get_all(
        self,
        limit: int | None = None,
        offset: int | None = 0,
        search: str | None = None,
    ) -> list[User]: ...

    async def count_all(
        self,
        search: str | None = None,
    ) -> int: ...

    async def create(self, create_user: CreateUser) -> User: ...

    async def update(self, user_id: uuid.UUID, update_user: UpdateUser) -> User: ...

    async def get_one_by_id(self, id: uuid.UUID) -> User | None: ...

    async def get_one_by_email(self, email: EmailStr) -> User | None: ...

    async def delete(self, user_id: uuid.UUID) -> bool: ...
