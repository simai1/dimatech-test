import uuid

from app.adapters.rest.dto.user_dto import CreateUserDto, UpdateUserDto, UserDto
from app.domains.account.account_service_port import AccountServicePort
from app.domains.user.user import CreateUser, UpdateUser, User
from app.domains.user.user_service_port import UserServicePort


class UserController:
    def __init__(self, service: UserServicePort, account_service: AccountServicePort):
        self.service = service
        self.account_service = account_service

    async def get_all(
        self, limit=None, offset=0, search=None
    ) -> tuple[list[UserDto], int]:
        users, total = await self.service.get_all(limit, offset, search)

        user_dtos = []
        for user in users:
            accounts = await self.account_service.get_user_accounts(user.id)
            user_dtos.append(UserDto.from_domain(user, accounts))

        return (user_dtos, total)

    async def create_user(self, create_user_dto: CreateUserDto):
        create_user = CreateUser(**create_user_dto.model_dump())

        user = await self.service.register(create_user)

        return UserDto.from_domain(user)

    async def update(self, user_id, update_user_dto: UpdateUserDto):
        update_user = UpdateUser(**update_user_dto.model_dump())

        user = await self.service.update(user_id, update_user)

        return UserDto.from_domain(user)

    async def get_one(self, user_id: uuid.UUID | None, email: str | None):
        user: User | None = None
        if user_id:
            user = await self.service.get_one_by_id(user_id)
        elif email:
            user = await self.service.get_one_by_email(email)

        return UserDto.from_domain(user)

    async def delete(self, user_id: uuid.UUID):
        await self.service.delete(user_id)
