import uuid

from fastapi import APIRouter, Depends, Query

from app.adapters.rest.controllers.user_controller import UserController
from app.adapters.rest.dependencies.auth import get_current_user, require_admin
from app.adapters.rest.dto.common.pagination_dto import PaginationMetaDto
from app.adapters.rest.dto.common.response_dto import ResponseDtoA
from app.adapters.rest.dto.user_dto import CreateUserDto, UpdateUserDto, UserDto
from app.composites.user_composite import get_controller
from app.domains.user.user import User

router = APIRouter()


@router.get("/me", response_model=UserDto)
async def get_self_info(
    user: User = Depends(get_current_user),
):
    return UserDto.from_domain(user)


@router.get(
    "/",
    response_model=ResponseDtoA[list[UserDto]],
    dependencies=[Depends(require_admin)],
)
async def get_all(
    controller: UserController = Depends(get_controller),
    limit: int = Query(
        None, ge=0, description="Максимальное количество событий на страницу"
    ),
    offset: int = Query(0, ge=0, description="Смещение от начала списка"),
    search: str = Query(None, description="Поисковая строка"),
) -> ResponseDtoA[list[UserDto]]:
    users, total = await controller.get_all(limit, offset, search)

    meta = PaginationMetaDto(total=total, limit=limit, offset=offset)

    return ResponseDtoA(data=users, meta=meta)


@router.get("/{user_id}", response_model=UserDto, dependencies=[Depends(require_admin)])
async def get_user(
    user_id: uuid.UUID,
    controller: UserController = Depends(get_controller),
):
    return await controller.get_one(user_id, None)


@router.post("/", response_model=UserDto, dependencies=[Depends(require_admin)])
async def create_user(
    create_user_dto: CreateUserDto,
    controller: UserController = Depends(get_controller),
):
    return await controller.create_user(create_user_dto)


@router.patch(
    "/{user_id}", response_model=UserDto, dependencies=[Depends(require_admin)]
)
async def update_user(
    user_id: uuid.UUID,
    update_user_dto: UpdateUserDto,
    controller: UserController = Depends(get_controller),
):
    return await controller.update(user_id, update_user_dto)


@router.delete("/{user_id}", response_model=None, dependencies=[Depends(require_admin)])
async def delete_user(
    user_id: uuid.UUID,
    controller: UserController = Depends(get_controller),
):
    await controller.delete(user_id)
