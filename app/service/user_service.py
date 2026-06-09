import uuid

from pydantic import EmailStr

from app.core.errors import AlreadyUsedError, NotFoundError, ValidationError
from app.domains.user.user import CreateUser, UpdateUser, User, ValidateUser
from app.domains.user.user_repo_port import UserRepoPort
from app.domains.user.user_service_port import UserServicePort
from app.utils.hash import verify


class UserService(UserServicePort):
    def __init__(self, repo: UserRepoPort):
        self.repo = repo

    async def get_all(
        self,
        limit: int | None = None,
        offset: int | None = 0,
        search: str | None = None,
    ) -> tuple[list[User], int]:
        users = await self.repo.get_all(limit, offset, search)
        total: int = await self.repo.count_all(search)
        return (users, total)

    async def register(self, create_user: CreateUser) -> User:
        user = await self.repo.get_one_by_email(create_user.email)
        if user is not None:
            raise AlreadyUsedError("email")
        user = await self.repo.create(create_user)
        return user

    async def update(self, user_id: uuid.UUID, update_user: UpdateUser) -> User:
        user = await self.repo.update(user_id, update_user)
        return user

    async def validate(self, validate_user: ValidateUser) -> User:
        user = await self.repo.get_one_by_email(validate_user.email)
        if user is None:
            raise NotFoundError("user", "email", validate_user.email)
        if not verify(validate_user.password, user.password_hash):
            raise ValidationError("user")
        return user

    async def get_one_by_id(self, user_id: uuid.UUID) -> User | None:
        return await self.repo.get_one_by_id(user_id)

    async def get_one_by_email(self, email: EmailStr) -> User | None:
        return await self.repo.get_one_by_email(email)

    async def delete(self, user_id: uuid.UUID) -> None:
        deleted = await self.repo.delete(user_id)
        if not deleted:
            raise NotFoundError("user", "id", user_id)
