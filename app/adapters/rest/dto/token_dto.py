from pydantic import BaseModel, Field


class TokenDto(BaseModel):
    access_token: str = Field(...)
    refresh_token: str = Field(...)
    token_type: str = Field(...)
    expires_in: int = Field(...)

    @classmethod
    def from_domain(cls, model):
        return cls(
            access_token=model.access_token,
            refresh_token=model.refresh_token,
            token_type=model.token_type,
            expires_in=model.expires_in,
        )
