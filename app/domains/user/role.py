from enum import Enum


class RoleEnum(Enum):
    ADMIN = "admin"
    USER = "user"

    def __str__(self):
        return self.value
