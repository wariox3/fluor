from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.master_database import get_master_db
from app.core.security import get_current_user
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.mas.models.ciudad import Ciudad
from app.modules.mas.schemas.ciudad import CiudadListResponse

router = APIRouter()


LISTA_CIUDAD = ListaConfig(
    pk=Ciudad.id,
    orden=[Ciudad.nombre.asc(), Ciudad.id.asc()],
    filtros={
        "nombre": Filtro(Ciudad.nombre, "contiene"),
        "codigo": Filtro(Ciudad.codigo),
        "estado_id": Filtro(Ciudad.estado_id),
    },
    relaciones=[Ciudad.estado],
)


@router.get("/lista", response_model=CiudadListResponse)
def lista(
    params: dict = Depends(LISTA_CIUDAD.params_lista),
    db: Session = Depends(get_master_db),
    current_user: dict = Depends(get_current_user),
):
    return paginar(db, LISTA_CIUDAD, params)
