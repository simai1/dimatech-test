import datetime
import re
import uuid

from pydantic import BaseModel, EmailStr, Field, field_validator

from app.adapters.rest.dto.account_dto import AccountDto
from app.domains.user.role import RoleEnum


class UserDto(BaseModel):
    id: uuid.UUID = Field(...)
    full_name: str = Field(...)
    email: str = Field(...)
    role: RoleEnum
    accounts: list[AccountDto] = []
    created_at: datetime.datetime = Field(...)
    updated_at: datetime.datetime = Field(...)

    @classmethod
    def from_domain(cls, model, accounts=None):
        return cls(
            id=model.id,
            full_name=model.full_name,
            email=model.email,
            role=model.role,
            accounts=[AccountDto.from_domain(acc) for acc in (accounts or [])],
            created_at=model.created_at,
            updated_at=model.updated_at,
        )


class CreateUserDto(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr = Field(...)
    password: str = Field(..., min_length=3, max_length=30)

    @field_validator("password")
    def validate_password(cls, value: str) -> str:
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")
        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least one uppercase letter")
        if not re.search(r"[a-z]", value):
            raise ValueError("Password must contain at least one lowercase letter")
        if not re.search(r"[0-9]", value):
            raise ValueError("Password must contain at least one digit")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            raise ValueError("Password must contain at least one special character")
        return value


class UpdateUserDto(BaseModel):
    full_name: str | None = Field(None)
    role: RoleEnum | None = Field(None)


class ValidateUserDto(BaseModel):
    email: EmailStr = Field(...)
    password: str = Field(...)
