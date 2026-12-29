from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.master_database import get_master_db
from app.core.security import get_current_user
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.mas.models.estado import Estado
from app.modules.mas.schemas.estado import EstadoListResponse

router = APIRouter()


LISTA_ESTADO = ListaConfig(
    pk=Estado.id,
    orden=[Estado.nombre.asc(), Estado.id.asc()],
    filtros={
        "nombre": Filtro(Estado.nombre, "contiene"),
        "codigo": Filtro(Estado.codigo),
        "pais_id": Filtro(Estado.pais_id),
    },
)


@router.get("/lista", response_model=EstadoListResponse)
def lista(
    params: dict = Depends(LISTA_ESTADO.params_lista),
    db: Session = Depends(get_master_db),
    current_user: dict = Depends(get_current_user),
):
    return paginar(db, LISTA_ESTADO, params)
