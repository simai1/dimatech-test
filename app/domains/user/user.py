import datetime
import uuid

from pydantic import BaseModel

from app.domains.user.role import RoleEnum


class User(BaseModel):
    id: uuid.UUID
    full_name: str
    email: str
    password_hash: str
    role: RoleEnum
    created_at: datetime.datetime
    updated_at: datetime.datetime


class CreateUser(BaseModel):
    full_name: str
    email: str
    password: str


class UpdateUser(BaseModel):
    full_name: str | None
    role: RoleEnum | None


class ValidateUser(BaseModel):
    email: str
    password: str
