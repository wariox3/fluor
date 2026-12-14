from typing import Optional

from pydantic import BaseModel


class SatelitalResponse(BaseModel):
    codigo_satelital_pk: int
    nombre: Optional[str]
    url: Optional[str]

    model_config = {"from_attributes": True}


class SatelitalListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[SatelitalResponse]
