from fastapi import Depends

from app.adapters.rest.controllers.auth_controller import AuthController
from app.composites.token_composite import get_service as get_token_service
from app.composites.user_composite import get_service as get_user_service
from app.domains.auth.auth_service_port import AuthServicePort
from app.domains.token.token_service_port import TokenServicePort
from app.domains.user.user_service_port import UserServicePort
from app.service.auth_service import AuthService


async def get_service(
    user_service: UserServicePort = Depends(get_user_service),
    token_service: TokenServicePort = Depends(get_token_service),
):
    return AuthService(user_service, token_service)


async def get_controller(service: AuthServicePort = Depends(get_service)):
    return AuthController(service)
