from typing import Optional

from pydantic import BaseModel


class TipoCarroceriaResponse(BaseModel):
    codigo_tipo_carroceria_pk: str
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class TipoCarroceriaListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[TipoCarroceriaResponse]
