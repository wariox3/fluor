from pydantic import BaseModel


class PaisResponse(BaseModel):
    id: int
    nombre: str
    codigo: str | None
    estado_inactivo: bool

    model_config = {"from_attributes": True}


class PaisListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[PaisResponse]
