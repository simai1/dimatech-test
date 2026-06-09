import datetime
import uuid

from pydantic import BaseModel


class Payment(BaseModel):
    id: uuid.UUID
    transaction_id: uuid.UUID
    amount: int
    account_id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime


class CreatePayment(BaseModel):
    transaction_id: uuid.UUID
    amount: int
    account_id: uuid.UUID
    user_id: uuid.UUID
