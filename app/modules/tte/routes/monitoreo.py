from datetime import datetime, date, timedelta
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func
from sqlalchemy.orm import Session, aliased
from typing import Optional

from app.core.tenant_database import get_tenant_db
from app.core.security import get_current_user
from app.modules.gen.models.tercero import Tercero
from app.modules.tte.models.ciudad import Ciudad
from app.modules.tte.models.conductor import Conductor
from app.modules.tte.models.despacho import Despacho
from app.modules.tte.models.monitoreo import Monitoreo
from app.modules.tte.models.monitoreo_seguimiento import MonitoreoSeguimiento
from app.modules.tte.models.satelital import Satelital
from app.modules.tte.models.vehiculo import Vehiculo
from app.modules.tte.schemas.monitoreo import (
    MonitoreoCreateRequest,
    MonitoreoResponse,
    MonitoreoListItemResponse,
    MonitoreoListResponse,
)

router = APIRouter()


def _query_nombres(query):
    """Agrega a la consulta de monitoreos los nombres de su estado y destino, los datos de su despacho y conductor, y el GPS del vehículo."""
    ciudad_destino = aliased(Ciudad)
    despacho_ciudad_origen = aliased(Ciudad)
    despacho_ciudad_destino = aliased(Ciudad)
    return (
        query.add_columns(
            ciudad_destino.nombre.label("ciudad_destino_nombre"),
            MonitoreoSeguimiento.nombre.label("monitoreo_seguimiento_nombre"),
            Despacho.numero.label("despacho_numero"),
            Despacho.numero_rndc.label("despacho_numero_rndc"),
            Conductor.nombre_corto.label("despacho_conductor_nombre"),
            Conductor.numero_identificacion.label("despacho_conductor_numero_identificacion"),
            Conductor.movil.label("despacho_conductor_movil"),
            Conductor.telefono.label("despacho_conductor_telefono"),
            Conductor.numero_licencia.label("despacho_conductor_numero_licencia"),
            Conductor.categoria_licencia.label("despacho_conductor_categoria_licencia"),
            Conductor.fecha_vence_licencia.label("despacho_conductor_fecha_vence_licencia"),
            Tercero.nombre_corto.label("despacho_cliente_nombre"),
            despacho_ciudad_origen.nombre.label("despacho_ciudad_origen_nombre"),
            despacho_ciudad_destino.nombre.label("despacho_ciudad_destino_nombre"),
            Satelital.nombre.label("vehiculo_satelital_nombre"),
            Satelital.url.label("vehiculo_satelital_url"),
            Vehiculo.usuario_satelital.label("vehiculo_satelital_usuario"),
            Vehiculo.clave_satelital.label("vehiculo_satelital_clave"),
        )
        .outerjoin(ciudad_destino, Monitoreo.codigo_ciudad_destino_fk == ciudad_destino.codigo_ciudad_pk)
        .outerjoin(MonitoreoSeguimiento, Monitoreo.codigo_monitoreo_seguimiento_fk == MonitoreoSeguimiento.codigo_monitoreo_seguimiento_pk)
        .outerjoin(Despacho, Monitoreo.codigo_despacho_fk == Despacho.codigo_despacho_pk)
        .outerjoin(Conductor, Despacho.codigo_conductor_fk == Conductor.codigo_conductor_pk)
        .outerjoin(Tercero, Despacho.codigo_cliente_fk == Tercero.codigo_tercero_pk)
        .outerjoin(despacho_ciudad_origen, Despacho.codigo_ciudad_origen_fk == despacho_ciudad_origen.codigo_ciudad_pk)
        .outerjoin(despacho_ciudad_destino, Despacho.codigo_ciudad_destino_fk == despacho_ciudad_destino.codigo_ciudad_pk)
        .outerjoin(Vehiculo, Monitoreo.codigo_vehiculo_fk == Vehiculo.codigo_vehiculo_pk)
        .outerjoin(Satelital, Vehiculo.codigo_satelital_fk == Satelital.codigo_satelital_pk)
    )


@router.post("/nuevo", response_model=MonitoreoResponse)
def nuevo(payload: MonitoreoCreateRequest, db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    monitoreo = Monitoreo(
        codigo_vehiculo_fk=payload.codigo_vehiculo_fk,
        codigo_despacho_fk=payload.codigo_despacho_fk,
        codigo_ciudad_destino_fk=payload.codigo_ciudad_destino_fk,
        codigo_monitoreo_seguimiento_fk=payload.codigo_monitoreo_seguimiento_fk,
        fecha_registro=datetime.now(),
        fecha_inicio=payload.fecha_inicio,
        fecha_fin=payload.fecha_fin,
        fecha_ultimo_reporte=payload.fecha_ultimo_reporte,
        fecha_proximo_reporte=payload.fecha_proximo_reporte,
        soporte=payload.soporte,
        comentario=payload.comentario,
    )

    db.add(monitoreo)
    db.commit()
    db.refresh(monitoreo)

    return monitoreo


@router.get("/lista", response_model=MonitoreoListResponse)
def lista(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=200),
    codigo_vehiculo_fk: Optional[str] = None,
    codigo_despacho_fk: Optional[int] = None,
    codigo_monitoreo_seguimiento_fk: Optional[int] = None,
    estado_cerrado: Optional[bool] = None,
    estado_terminado: Optional[bool] = None,
    estado_anulado: Optional[bool] = None,
    fecha_desde: Optional[date] = None,
    fecha_hasta: Optional[date] = None,
    db: Session = Depends(get_tenant_db),
    current_user: dict = Depends(get_current_user),
):
    query = db.query(Monitoreo)
    if codigo_vehiculo_fk is not None:
        query = query.filter(Monitoreo.codigo_vehiculo_fk == codigo_vehiculo_fk)
    if codigo_despacho_fk is not None:
        query = query.filter(Monitoreo.codigo_despacho_fk == codigo_despacho_fk)
    if codigo_monitoreo_seguimiento_fk is not None:
        query = query.filter(Monitoreo.codigo_monitoreo_seguimiento_fk == codigo_monitoreo_seguimiento_fk)
    if estado_cerrado is not None:
        query = query.filter(Monitoreo.estado_cerrado == estado_cerrado)
    if estado_terminado is not None:
        query = query.filter(Monitoreo.estado_terminado == estado_terminado)
    if estado_anulado is not None:
        query = query.filter(Monitoreo.estado_anulado == estado_anulado)
    if fecha_desde is not None:
        query = query.filter(Monitoreo.fecha_registro >= fecha_desde)
    if fecha_hasta is not None:
        # fecha_registro es DateTime: se incluye el día completo de fecha_hasta
        query = query.filter(Monitoreo.fecha_registro < fecha_hasta + timedelta(days=1))
    total = query.with_entities(func.count(Monitoreo.codigo_monitoreo_pk)).scalar()
    offset = (page - 1) * size
    rows = (
        _query_nombres(query)
        .order_by(Monitoreo.codigo_monitoreo_pk.desc())
        .offset(offset)
        .limit(size)
        .all()
    )
    items = [
        MonitoreoListItemResponse(
            **MonitoreoResponse.model_validate(row.Monitoreo).model_dump(),
            **{campo: valor for campo, valor in row._mapping.items() if campo != "Monitoreo"},
        )
        for row in rows
    ]
    return MonitoreoListResponse(total=total, page=page, size=size, items=items)


@router.get("/detalle/{codigo_monitoreo_pk}", response_model=MonitoreoListItemResponse)
def detalle(codigo_monitoreo_pk: int, db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    row = _query_nombres(db.query(Monitoreo)).filter(Monitoreo.codigo_monitoreo_pk == codigo_monitoreo_pk).first()

    if not row:
        raise HTTPException(status_code=404, detail="Monitoreo no encontrado")

    return MonitoreoListItemResponse(
        **MonitoreoResponse.model_validate(row.Monitoreo).model_dump(),
        **{campo: valor for campo, valor in row._mapping.items() if campo != "Monitoreo"},
    )
