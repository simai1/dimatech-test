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
    ) -> list[User]:
        """Возвращает список пользователей с пагинацией и поиском."""
        ...

    async def count_all(
        self,
        search: str | None = None,
    ) -> int:
        """Возвращает общее количество пользователей с учётом поиска."""
        ...

    async def create(self, create_user: CreateUser) -> User:
        """Создаёт нового пользователя и возвращает его."""
        ...

    async def update(self, user_id: uuid.UUID, update_user: UpdateUser) -> User:
        """Обновляет данные пользователя и возвращает обновлённый объект."""
        ...

    async def get_one_by_id(self, id: uuid.UUID) -> User | None:
        """Возвращает пользователя по ID или None."""
        ...

    async def get_one_by_email(self, email: EmailStr) -> User | None:
        """Возвращает пользователя по email или None."""
        ...

    async def delete(self, user_id: uuid.UUID) -> bool:
        """Удаляет пользователя и возвращает True, если запись была удалена."""
        ...
