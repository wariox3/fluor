from typing import Optional

from pydantic import BaseModel


class RhResponse(BaseModel):
    codigo_rh_pk: str
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class RhListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[RhResponse]
