from typing import Optional

from pydantic import BaseModel


class TipoCombustibleResponse(BaseModel):
    codigo_tipo_combustible_pk: str
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class TipoCombustibleListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[TipoCombustibleResponse]
