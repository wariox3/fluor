from pydantic import BaseModel


class IdentificacionResponse(BaseModel):
    id: int
    nombre: str
    abreviatura: str | None
    codigo: str | None
    orden: int
    tipo_persona_id: int | None
    pais_id: int | None

    model_config = {"from_attributes": True}


class IdentificacionListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[IdentificacionResponse]
