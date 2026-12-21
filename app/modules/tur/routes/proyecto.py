from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tur.models.proyecto import TurProyecto
from app.modules.tur.schemas.proyecto import ProyectoListResponse

router = APIRouter()


LISTA_PROYECTO = ListaConfig(
    pk=TurProyecto.codigo_proyecto_pk,
    orden=[TurProyecto.nombre.asc(), TurProyecto.codigo_proyecto_pk.asc()],
    filtros={
        "codigo_proyecto_pk": Filtro(TurProyecto.codigo_proyecto_pk),
        "nombre": Filtro(TurProyecto.nombre, "contiene"),
    },
    ordenables={
        "codigo_proyecto_pk": TurProyecto.codigo_proyecto_pk,
        "nombre": TurProyecto.nombre,
    },
)


@router.get("/lista", response_model=ProyectoListResponse)
def lista(params: dict = Depends(LISTA_PROYECTO.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_PROYECTO, params)
