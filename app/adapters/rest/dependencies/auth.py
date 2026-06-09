import uuid

from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.composites.token_composite import get_service as get_token_service
from app.composites.user_composite import get_service as get_user_service
from app.core.errors import TokenExpiredError, TokenInvalidError
from app.domains.token.token import Payload
from app.domains.user.role import RoleEnum
from app.domains.user.user import User
from app.service.token_service import TokenService
from app.service.user_service import UserService

security = HTTPBearer()


async def get_token(
    credentials: HTTPAuthorizationCredentials = Security(security),
) -> str:
    return credentials.credentials


async def get_current_user(
    token: str = Depends(get_token),
    token_service: TokenService = Depends(get_token_service),
    user_service: UserService = Depends(get_user_service),
) -> User:
    try:
        payload: Payload = token_service.validate_access_token(token)
        user = await user_service.get_one_by_id(uuid.UUID(payload.sub))
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    except (TokenExpiredError, TokenInvalidError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def require_admin(current_user: User = Depends(get_current_user)) -> None:
    if current_user.role != RoleEnum.ADMIN:
        raise HTTPException(status_code=403, detail="Admins only")
