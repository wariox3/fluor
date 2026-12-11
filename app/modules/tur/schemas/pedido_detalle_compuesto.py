from pydantic import BaseModel
from typing import Optional
from datetime import time


class PedidoDetalleCompuestoResponse(BaseModel):
    codigo_pedido_detalle_compuesto_pk: int
    codigo_pedido_detalle_fk: int
    codigo_concepto_fk: Optional[int]
    codigo_modalidad_fk: Optional[str]
    periodo: Optional[str]
    dia_desde: Optional[int]
    dia_hasta: Optional[int]
    dias_reales: Optional[bool]
    hora_desde: Optional[time]
    hora_hasta: Optional[time]
    dias: Optional[int]
    horas_unidad: Optional[float]
    horas_diurnas_unidad: Optional[float]
    horas_nocturnas_unidad: Optional[float]
    horas: Optional[int]
    horas_diurnas: Optional[int]
    horas_nocturnas: Optional[int]
    cantidad: Optional[int]
    vr_precio_ajustado: Optional[float]
    vr_precio_minimo: Optional[float]
    vr_precio: Optional[float]
    vr_subtotal: Optional[float]
    vr_iva: Optional[float]
    vr_base_iva: Optional[float]
    vr_total: Optional[float]
    porcentaje_iva: Optional[float]
    lunes: Optional[bool]
    martes: Optional[bool]
    miercoles: Optional[bool]
    jueves: Optional[bool]
    viernes: Optional[bool]
    sabado: Optional[bool]
    domingo: Optional[bool]
    festivo: Optional[bool]
    dia_31: Optional[bool]
    detalle: Optional[str]
    cortesia: Optional[bool]
    horario: Optional[str]
    compuesto: Optional[bool]

    model_config = {"from_attributes": True}


class PedidoDetalleCompuestoListItemResponse(PedidoDetalleCompuestoResponse):
    pedido_detalle_codigo_pedido_fk: Optional[int]
    pedido_detalle_codigo_puesto_fk: Optional[int]
    modalidad_nombre: Optional[str]


class PedidoDetalleCompuestoListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[PedidoDetalleCompuestoListItemResponse]
