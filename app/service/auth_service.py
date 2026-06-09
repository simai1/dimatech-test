import uuid

from app.core.config import settings
from app.core.errors import NotFoundError
from app.domains.auth.auth_service_port import AuthServicePort
from app.domains.token.token import Token
from app.domains.token.token_service_port import TokenServicePort
from app.domains.user.user import User, ValidateUser
from app.domains.user.user_service_port import UserServicePort


class AuthService(AuthServicePort):
    def __init__(
        self, user_service: UserServicePort, token_service: TokenServicePort
    ) -> None:
        self.user_service = user_service
        self.token_service = token_service
        self.access_token_expire_seconds = settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60

    def _create_token_pair(self, user: User) -> Token:
        return Token(
            access_token=self.token_service.generate_access_token(user),
            refresh_token=self.token_service.generate_refresh_token(user),
            token_type="Bearer",
            expires_in=self.access_token_expire_seconds,
        )

    async def login(self, validate_user: ValidateUser) -> Token:
        user = await self.user_service.validate(validate_user)

        token = self._create_token_pair(user)

        return token

    async def refresh(self, refresh_token: str) -> Token:
        payload = self.token_service.validate_refresh_token(refresh_token)

        user = await self.user_service.get_one_by_id(uuid.UUID(payload.sub))
        if not user:
            raise NotFoundError("user", "id", payload.sub)

        token = self._create_token_pair(user)

        return token
