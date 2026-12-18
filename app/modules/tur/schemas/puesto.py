from pydantic import BaseModel
from typing import Optional


class PuestoResponse(BaseModel):
    codigo_puesto_pk: int
    nombre: Optional[str]
    nombre_corto: Optional[str]
    direccion: Optional[str]
    telefono: Optional[str]
    celular: Optional[str]
    latitud: Optional[float]
    longitud: Optional[float]
    reinversion: Optional[bool]
    ciudad_nombre: Optional[str]
    zona_nombre: Optional[str]
    subzona_nombre: Optional[str]
    area_nombre: Optional[str]
    subarea_nombre: Optional[str]
    codigo_proyecto_fk: Optional[int]
    proyecto_nombre: Optional[str]
    codigo_tercero_fk: Optional[int]
    tercero_numero_identificacion: Optional[str]
    tercero_nombre_corto: Optional[str]
    codigo_operacion_fk: Optional[int]
    operacion_nombre: Optional[str]
    codigo_coordinador_fk: Optional[str]
    coordinador_nombre: Optional[str]

    model_config = {"from_attributes": True}


class PuestoListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[PuestoResponse]
