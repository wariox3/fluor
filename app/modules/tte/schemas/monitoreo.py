from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel


class MonitoreoCreateRequest(BaseModel):
    codigo_vehiculo_fk: Optional[str] = None
    codigo_despacho_fk: Optional[int] = None
    codigo_ciudad_destino_fk: Optional[str] = None
    codigo_monitoreo_seguimiento_fk: Optional[int] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    fecha_ultimo_reporte: Optional[datetime] = None
    fecha_proximo_reporte: Optional[datetime] = None
    soporte: Optional[str] = None
    comentario: Optional[str] = None


class MonitoreoResponse(BaseModel):
    codigo_monitoreo_pk: int
    codigo_vehiculo_fk: Optional[str]
    codigo_despacho_fk: Optional[int]
    codigo_ciudad_destino_fk: Optional[str]
    codigo_monitoreo_seguimiento_fk: Optional[int]
    fecha_registro: Optional[datetime]
    fecha_inicio: Optional[datetime]
    fecha_fin: Optional[datetime]
    fecha_ultimo_reporte: Optional[datetime]
    fecha_proximo_reporte: Optional[datetime]
    soporte: Optional[str]
    comentario: Optional[str]
    estado_autorizado: Optional[bool]
    estado_aprobado: Optional[bool]
    estado_anulado: Optional[bool]
    estado_cerrado: Optional[bool]
    estado_terminado: Optional[bool]

    model_config = {"from_attributes": True}


class MonitoreoListItemResponse(MonitoreoResponse):
    ciudad_destino_nombre: Optional[str] = None
    monitoreo_seguimiento_nombre: Optional[str] = None
    despacho_numero: Optional[int] = None
    despacho_numero_rndc: Optional[str] = None
    despacho_conductor_nombre: Optional[str] = None
    despacho_conductor_numero_identificacion: Optional[str] = None
    despacho_conductor_movil: Optional[str] = None
    despacho_conductor_telefono: Optional[str] = None
    despacho_conductor_numero_licencia: Optional[str] = None
    despacho_conductor_categoria_licencia: Optional[str] = None
    despacho_conductor_fecha_vence_licencia: Optional[date] = None
    despacho_cliente_nombre: Optional[str] = None
    despacho_ciudad_origen_nombre: Optional[str] = None
    despacho_ciudad_destino_nombre: Optional[str] = None
    vehiculo_satelital_nombre: Optional[str] = None
    vehiculo_satelital_url: Optional[str] = None
    vehiculo_satelital_usuario: Optional[str] = None
    vehiculo_satelital_clave: Optional[str] = None


class MonitoreoListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[MonitoreoListItemResponse]
