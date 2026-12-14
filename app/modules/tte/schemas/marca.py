from typing import Optional

from pydantic import BaseModel


class MarcaResponse(BaseModel):
    codigo_marca_pk: str
    nombre: Optional[str]
    remolque: Optional[bool]

    model_config = {"from_attributes": True}


class MarcaListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[MarcaResponse]
