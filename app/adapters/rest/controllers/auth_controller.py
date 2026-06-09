from app.adapters.rest.dto.token_dto import TokenDto
from app.adapters.rest.dto.user_dto import ValidateUserDto
from app.domains.auth.auth_service_port import AuthServicePort
from app.domains.user.user import ValidateUser


class AuthController:
    def __init__(self, service: AuthServicePort):
        self.service = service

    async def login(self, validate_user_dto: ValidateUserDto) -> TokenDto:
        validate_user = ValidateUser(**validate_user_dto.model_dump())
        token = await self.service.login(validate_user)

        return TokenDto.from_domain(token)

    async def refresh(self, refresh_token: str) -> TokenDto:
        token = await self.service.refresh(refresh_token)
        return TokenDto.from_domain(token)
