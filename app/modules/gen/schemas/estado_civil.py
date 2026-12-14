from typing import Optional

from pydantic import BaseModel


class EstadoCivilResponse(BaseModel):
    codigo_estado_civil_pk: str
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class EstadoCivilListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[EstadoCivilResponse]
