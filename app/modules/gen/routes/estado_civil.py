from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.gen.models.estado_civil import EstadoCivil
from app.modules.gen.schemas.estado_civil import EstadoCivilListResponse

router = APIRouter()


LISTA_ESTADO_CIVIL = ListaConfig(
    pk=EstadoCivil.codigo_estado_civil_pk,
    orden=[EstadoCivil.nombre.asc(), EstadoCivil.codigo_estado_civil_pk.asc()],
    filtros={
        "codigo_estado_civil_pk": Filtro(EstadoCivil.codigo_estado_civil_pk),
        "nombre": Filtro(EstadoCivil.nombre, "contiene"),
    },
    ordenables={
        "codigo_estado_civil_pk": EstadoCivil.codigo_estado_civil_pk,
        "nombre": EstadoCivil.nombre,
    },
)


@router.get("/lista", response_model=EstadoCivilListResponse)
def lista(params: dict = Depends(LISTA_ESTADO_CIVIL.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_ESTADO_CIVIL, params)
