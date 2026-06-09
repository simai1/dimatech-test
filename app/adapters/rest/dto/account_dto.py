import uuid
from datetime import datetime

from pydantic import BaseModel


class AccountDto(BaseModel):
    id: uuid.UUID
    balance: int
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_domain(cls, account):
        return cls(
            id=account.id,
            balance=account.balance,
            user_id=account.user_id,
            created_at=account.created_at,
            updated_at=account.updated_at,
        )
