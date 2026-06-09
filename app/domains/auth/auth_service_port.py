from typing import Protocol

from app.domains.token.token import Token
from app.domains.user.user import User, ValidateUser


class AuthServicePort(Protocol):
    def _create_token_pair(self, user: User) -> Token:
        """Создаёт пару access и refresh токенов для пользователя."""
        ...

    async def login(self, validate_user: ValidateUser) -> Token:
        """Аутентифицирует пользователя и возвращает токены."""
        ...

    async def refresh(self, refresh_token: str) -> Token:
        """Валидирует refresh токен и выдаёт новую пару токенов."""
        ...
