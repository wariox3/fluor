from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func
from sqlalchemy.orm import Session
from typing import Optional

from app.core.tenant_database import get_tenant_db
from app.core.master_database import get_master_db
from app.core.security import get_current_user
from app.modules.tte.models.monitoreo import Monitoreo
from app.modules.tte.models.monitoreo_detalle import MonitoreoDetalle
from app.modules.tte.models.monitoreo_seguimiento import MonitoreoSeguimiento
from app.modules.tte.schemas.monitoreo_detalle import (
    MonitoreoDetalleCreateRequest,
    MonitoreoDetalleResponse,
    MonitoreoDetalleListItemResponse,
    MonitoreoDetalleListResponse,
)
from app.modules.tte.services import guia as guia_service

router = APIRouter()

# Igual que holmio: el próximo reporte del monitoreo se programa 90 minutos después del último
MINUTOS_PROXIMO_REPORTE = 90


@router.post("/nuevo", response_model=MonitoreoDetalleResponse)
def nuevo(payload: MonitoreoDetalleCreateRequest, db: Session = Depends(get_tenant_db), master_db: Session = Depends(get_master_db), current_user: dict = Depends(get_current_user)):
    monitoreo = db.query(Monitoreo).filter(Monitoreo.codigo_monitoreo_pk == payload.codigo_monitoreo_fk).first()
    if not monitoreo:
        raise HTTPException(status_code=404, detail="Monitoreo no encontrado")

    if payload.codigo_monitoreo_seguimiento_fk is not None:
        if not db.query(MonitoreoSeguimiento).filter(MonitoreoSeguimiento.codigo_monitoreo_seguimiento_pk == payload.codigo_monitoreo_seguimiento_fk).first():
            raise HTTPException(status_code=404, detail="Estado de seguimiento no encontrado")

    fecha_actual = datetime.now()
    detalle = MonitoreoDetalle(
        codigo_monitoreo_fk=payload.codigo_monitoreo_fk,
        codigo_monitoreo_seguimiento_fk=payload.codigo_monitoreo_seguimiento_fk,
        fecha_registro=fecha_actual,
        fecha_reporte=payload.fecha_reporte or fecha_actual,
        usuario=payload.usuario or guia_service.usuario_autenticado(master_db, current_user),
        notificar_reporte=payload.notificar_reporte,
        enviar_rndc=payload.enviar_rndc,
        numero_rndc=payload.numero_rndc,
        comentario=payload.comentario,
    )

    # El último reporte del detalle actualiza el seguimiento del monitoreo
    monitoreo.fecha_ultimo_reporte = fecha_actual
    monitoreo.fecha_proximo_reporte = fecha_actual + timedelta(minutes=MINUTOS_PROXIMO_REPORTE)
    if payload.codigo_monitoreo_seguimiento_fk is not None:
        monitoreo.codigo_monitoreo_seguimiento_fk = payload.codigo_monitoreo_seguimiento_fk

    db.add(detalle)
    db.commit()
    db.refresh(detalle)

    return detalle


@router.get("/lista", response_model=MonitoreoDetalleListResponse)
def lista(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=200),
    codigo_monitoreo_fk: Optional[int] = None,
    codigo_monitoreo_seguimiento_fk: Optional[int] = None,
    db: Session = Depends(get_tenant_db),
    current_user: dict = Depends(get_current_user),
):
    query = db.query(MonitoreoDetalle)
    if codigo_monitoreo_fk is not None:
        query = query.filter(MonitoreoDetalle.codigo_monitoreo_fk == codigo_monitoreo_fk)
    if codigo_monitoreo_seguimiento_fk is not None:
        query = query.filter(MonitoreoDetalle.codigo_monitoreo_seguimiento_fk == codigo_monitoreo_seguimiento_fk)
    total = query.with_entities(func.count(MonitoreoDetalle.codigo_monitoreo_detalle_pk)).scalar()
    offset = (page - 1) * size
    rows = (
        query.add_columns(MonitoreoSeguimiento.nombre.label("monitoreo_seguimiento_nombre"))
        .outerjoin(MonitoreoSeguimiento, MonitoreoDetalle.codigo_monitoreo_seguimiento_fk == MonitoreoSeguimiento.codigo_monitoreo_seguimiento_pk)
        .order_by(MonitoreoDetalle.codigo_monitoreo_detalle_pk.desc())
        .offset(offset)
        .limit(size)
        .all()
    )
    items = [
        MonitoreoDetalleListItemResponse(
            **MonitoreoDetalleResponse.model_validate(row.MonitoreoDetalle).model_dump(),
            monitoreo_seguimiento_nombre=row.monitoreo_seguimiento_nombre,
        )
        for row in rows
    ]
    return MonitoreoDetalleListResponse(total=total, page=page, size=size, items=items)
