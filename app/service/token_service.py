import datetime

from jose import ExpiredSignatureError, JWTError, jwt

from app.core.config import settings
from app.core.errors import TokenExpiredError, TokenInvalidError
from app.core.logger import logger
from app.domains.token.token import Payload
from app.domains.token.token_service_port import TokenServicePort
from app.domains.user.user import User


class TokenService(TokenServicePort):
    def __init__(self) -> None:
        self.secret_key = settings.JWT_SECRET
        self.algorithm = settings.JWT_ALGORITHM

    def generate_access_token(self, user: User) -> str:
        now = datetime.datetime.now(datetime.timezone.utc)
        payload = Payload(
            sub=str(user.id),
            iat=now,
            exp=now + datetime.timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return jwt.encode(
            payload.model_dump(), self.secret_key, algorithm=self.algorithm
        )

    def generate_refresh_token(self, user: User) -> str:
        now = datetime.datetime.now(datetime.timezone.utc)
        payload = Payload(
            sub=str(user.id),
            iat=now,
            exp=now + datetime.timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
        )
        return jwt.encode(
            payload.model_dump(), self.secret_key, algorithm=self.algorithm
        )

    def validate_access_token(self, token: str) -> Payload:
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return Payload(**payload)
        except ExpiredSignatureError:
            logger.info("Access token expired")
            raise TokenExpiredError("Access token expired")
        except JWTError:
            logger.warning("Invalid JWT")
            raise TokenInvalidError("Invalid access token")

    def validate_refresh_token(self, token: str) -> Payload:
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return Payload(**payload)
        except ExpiredSignatureError:
            logger.info("Access token expired")
            raise TokenExpiredError("Refresh token expired")
        except JWTError:
            logger.warning("Invalid JWT")
            raise TokenInvalidError("Invalid refresh token")
