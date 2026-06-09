import datetime

from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int


class Payload(BaseModel):
    sub: str
    iat: datetime.datetime
    exp: datetime.datetime
