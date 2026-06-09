from typing import Protocol

from app.domains.token.token import Payload
from app.domains.user.user import User


class TokenServicePort(Protocol):
    def generate_access_token(self, user: User) -> str: ...

    def generate_refresh_token(self, user: User) -> str: ...

    def validate_access_token(self, token: str) -> Payload: ...

    def validate_refresh_token(self, token: str) -> Payload: ...
