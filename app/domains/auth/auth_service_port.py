from typing import Protocol

from app.domains.token.token import Token
from app.domains.user.user import User, ValidateUser


class AuthServicePort(Protocol):
    def _create_token_pair(self, user: User) -> Token: ...

    async def login(self, validate_user: ValidateUser) -> Token: ...

    async def refresh(self, refresh_token: str) -> Token: ...
