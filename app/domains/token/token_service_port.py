from typing import Protocol

from app.domains.token.token import Payload
from app.domains.user.user import User


class TokenServicePort(Protocol):
    def generate_access_token(self, user: User) -> str:
        """Генерирует короткоживущий access токен для пользователя."""
        ...

    def generate_refresh_token(self, user: User) -> str:
        """Генерирует долгоживущий refresh токен для пользователя."""
        ...

    def validate_access_token(self, token: str) -> Payload:
        """Проверяет access токен и возвращает его полезную нагрузку."""
        ...

    def validate_refresh_token(self, token: str) -> Payload:
        """Проверяет refresh токен и возвращает его полезную нагрузку."""
        ...
