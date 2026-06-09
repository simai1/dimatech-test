import uuid

from pydantic import BaseModel, Field


class TransactionWebhookDto(BaseModel):
    transaction_id: uuid.UUID = Field(...)
    account_id: uuid.UUID = Field(...)
    user_id: uuid.UUID = Field(...)
    amount: int = Field(..., description="В копейках")
    signature: str = Field(...)


class GenerateSignatureRequest(BaseModel):
    transaction_id: uuid.UUID
    user_id: uuid.UUID
    account_id: uuid.UUID
    amount: int
    secret_key: str
