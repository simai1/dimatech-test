from typing import TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class PaginationMetaDto(BaseModel):
    total: int
    limit: int | None
    offset: int
