from fastapi import APIRouter, Body, Depends

from app.adapters.rest.controllers.auth_controller import AuthController
from app.adapters.rest.dto.token_dto import TokenDto
from app.adapters.rest.dto.user_dto import ValidateUserDto
from app.composites.auth_composite import get_controller as get_auth_controller

router = APIRouter()


@router.post("/login", response_model=TokenDto)
async def login(
    validate_user_dto: ValidateUserDto,
    controller: AuthController = Depends(get_auth_controller),
):
    return await controller.login(validate_user_dto)


@router.post("/refresh", response_model=TokenDto)
async def refresh(
    refresh_token: str = Body(..., embed=True),
    controller: AuthController = Depends(get_auth_controller),
) -> TokenDto:
    return await controller.refresh(refresh_token)
