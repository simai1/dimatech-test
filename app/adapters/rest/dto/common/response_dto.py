from typing import Generic, TypeVar

from pydantic import BaseModel, Field

from app.adapters.rest.dto.common.pagination_dto import PaginationMetaDto

T = TypeVar("T")


class ResponseDto(BaseModel, Generic[T]):
    data: T
    meta: PaginationMetaDto | None = Field(
        None,
        examples=[None],
    )

    def __init__(self, **data):
        super().__init__(**data)

        if data.get("meta") is None:
            self.meta = None


class ResponseDtoA(ResponseDto[T]):
    meta: PaginationMetaDto | None = Field(
        None,
        examples=[{"total": "10", "limit": 5, "offset": 5}],
    )
