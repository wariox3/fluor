from pydantic import BaseModel


class ProyectoResponse(BaseModel):
    codigo_proyecto_pk: int
    nombre: str

    model_config = {"from_attributes": True}


class ProyectoListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[ProyectoResponse]
