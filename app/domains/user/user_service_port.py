import uuid
from typing import Protocol

from pydantic import EmailStr

from app.domains.user.user import CreateUser, UpdateUser, User, ValidateUser


class UserServicePort(Protocol):
    async def get_all(
        self,
        limit: int | None = None,
        offset: int | None = 0,
        search: str | None = None,
    ) -> tuple[list[User], int]:
        """Возвращает список пользователей и их общее количество с пагинацией и поиском."""
        ...

    async def register(self, create_user: CreateUser) -> User:
        """Регистрирует нового пользователя (хеширует пароль, создаёт запись)."""
        ...

    async def validate(self, validate_user: ValidateUser) -> User:
        """Проверяет email и пароль, возвращает пользователя при успехе или выбрасывает исключение."""
        ...

    async def update(self, user_id: uuid.UUID, update_user: UpdateUser) -> User:
        """Обновляет данные пользователя и возвращает обновлённый объект."""
        ...

    async def get_one_by_id(self, user_id: uuid.UUID) -> User | None:
        """Возвращает пользователя по ID или None."""
        ...

    async def get_one_by_email(self, email: EmailStr) -> User | None:
        """Возвращает пользователя по email или None."""
        ...

    async def delete(self, user_id: uuid.UUID) -> None:
        """Удаляет пользователя."""
        ...
