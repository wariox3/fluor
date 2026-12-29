from pydantic import BaseModel


class EstadoResponse(BaseModel):
    id: int
    nombre: str
    codigo: str | None
    pais_id: int

    model_config = {"from_attributes": True}


class EstadoListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[EstadoResponse]
