from typing import Optional

from pydantic import BaseModel


class LineaResponse(BaseModel):
    codigo_linea_pk: str
    nombre: Optional[str]
    codigo_marca_fk: Optional[str]

    model_config = {"from_attributes": True}


class LineaListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[LineaResponse]
