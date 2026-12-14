from typing import Optional

from pydantic import BaseModel


class AseguradoraResponse(BaseModel):
    codigo_aseguradora_pk: int
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class AseguradoraListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[AseguradoraResponse]
