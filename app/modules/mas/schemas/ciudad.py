from pydantic import BaseModel


class CiudadResponse(BaseModel):
    id: int
    nombre: str
    codigo: str | None
    estado_id: int
    estado_nombre: str

    model_config = {"from_attributes": True}


class CiudadListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[CiudadResponse]
