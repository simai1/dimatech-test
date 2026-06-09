import datetime
import uuid

from pydantic import BaseModel


class Account(BaseModel):
    id: uuid.UUID
    balance: int
    user_id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
