from typing import Optional

from pydantic import BaseModel


class MonitoreoSeguimientoResponse(BaseModel):
    codigo_monitoreo_seguimiento_pk: int
    nombre: Optional[str]

    model_config = {"from_attributes": True}


class MonitoreoSeguimientoListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[MonitoreoSeguimientoResponse]
