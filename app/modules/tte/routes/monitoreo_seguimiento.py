from fastapi import APIRouter, Depends, Query
from sqlalchemy import func
from sqlalchemy.orm import Session
from typing import Optional

from app.core.tenant_database import get_tenant_db
from app.core.security import get_current_user
from app.modules.tte.models.monitoreo_seguimiento import MonitoreoSeguimiento
from app.modules.tte.schemas.monitoreo_seguimiento import MonitoreoSeguimientoListResponse

router = APIRouter()


@router.get("/lista", response_model=MonitoreoSeguimientoListResponse)
def lista(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=200),
    pk: Optional[int] = None,
    nombre: Optional[str] = None,
    db: Session = Depends(get_tenant_db),
    current_user: dict = Depends(get_current_user),
):
    query = db.query(MonitoreoSeguimiento)
    if pk is not None:
        query = query.filter(MonitoreoSeguimiento.codigo_monitoreo_seguimiento_pk == pk)
    if nombre:
        query = query.filter(MonitoreoSeguimiento.nombre.ilike(f"%{nombre}%"))

    total = query.with_entities(func.count(MonitoreoSeguimiento.codigo_monitoreo_seguimiento_pk)).scalar()
    offset = (page - 1) * size
    items = query.order_by(MonitoreoSeguimiento.nombre.asc()).offset(offset).limit(size).all()
    return MonitoreoSeguimientoListResponse(total=total, page=page, size=size, items=items)
