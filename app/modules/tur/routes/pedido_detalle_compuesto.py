from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.core.tenant_database import get_tenant_db
from app.core.security import get_current_user
from app.core.utils import Filtro, ListaConfig
from app.modules.tur.models.modalidad import Modalidad
from app.modules.tur.models.pedido import Pedido
from app.modules.tur.models.pedido_detalle import PedidoDetalle
from app.modules.tur.models.pedido_detalle_compuesto import PedidoDetalleCompuesto
from app.modules.tur.schemas.pedido_detalle_compuesto import (
    PedidoDetalleCompuestoListItemResponse,
    PedidoDetalleCompuestoListResponse,
    PedidoDetalleCompuestoResponse,
)

router = APIRouter()


LISTA_PEDIDO_DETALLE_COMPUESTO = ListaConfig(
    pk=PedidoDetalleCompuesto.codigo_pedido_detalle_compuesto_pk,
    orden=[PedidoDetalleCompuesto.codigo_pedido_detalle_compuesto_pk.desc()],
    filtros={
        "codigo_pedido_detalle_fk": Filtro(PedidoDetalleCompuesto.codigo_pedido_detalle_fk, descripcion="Líneas de un detalle"),
        "codigo_pedido_fk": Filtro(PedidoDetalle.codigo_pedido_fk, descripcion="Líneas de todos los detalles de un pedido"),
        "tercero_id": Filtro(Pedido.codigo_tercero_fk, descripcion="Cliente del pedido"),
        "anio": Filtro(PedidoDetalle.anio, descripcion="Año del detalle"),
        "mes": Filtro(PedidoDetalle.mes, descripcion="Mes del detalle"),
        "codigo_puesto_fk": Filtro(PedidoDetalle.codigo_puesto_fk, descripcion="Puesto del detalle"),
    },
    ordenables={
        "codigo_pedido_detalle_compuesto_pk": PedidoDetalleCompuesto.codigo_pedido_detalle_compuesto_pk,
        "dia_desde": PedidoDetalleCompuesto.dia_desde,
        "hora_desde": PedidoDetalleCompuesto.hora_desde,
    },
)


@router.get("/lista", response_model=PedidoDetalleCompuestoListResponse)
def lista(params: dict = Depends(LISTA_PEDIDO_DETALLE_COMPUESTO.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    """Líneas de los detalles compuestos, con el pedido, puesto y modalidad del detalle padre."""
    # Los filtros de pedido, puesto, año y mes son del detalle padre: siempre se cruza con él
    query = (
        LISTA_PEDIDO_DETALLE_COMPUESTO.query(db, params)
        .join(PedidoDetalle, PedidoDetalleCompuesto.codigo_pedido_detalle_fk == PedidoDetalle.codigo_pedido_detalle_pk)
        .outerjoin(Pedido, PedidoDetalle.codigo_pedido_fk == Pedido.codigo_pedido_pk)
    )
    total = query.with_entities(func.count(PedidoDetalleCompuesto.codigo_pedido_detalle_compuesto_pk)).scalar()
    page, size = params["page"], params["size"]
    rows = (
        LISTA_PEDIDO_DETALLE_COMPUESTO.ordenar(
            query.add_columns(
                PedidoDetalle.codigo_pedido_fk.label("pedido_detalle_codigo_pedido_fk"),
                PedidoDetalle.codigo_puesto_fk.label("pedido_detalle_codigo_puesto_fk"),
                Modalidad.nombre.label("modalidad_nombre"),
            ).outerjoin(Modalidad, PedidoDetalleCompuesto.codigo_modalidad_fk == Modalidad.codigo_modalidad_pk),
            params,
        )
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )
    items = [
        PedidoDetalleCompuestoListItemResponse(
            **PedidoDetalleCompuestoResponse.model_validate(row.PedidoDetalleCompuesto).model_dump(),
            **{campo: valor for campo, valor in row._mapping.items() if campo != "PedidoDetalleCompuesto"},
        )
        for row in rows
    ]
    return PedidoDetalleCompuestoListResponse(total=total, page=page, size=size, items=items)
