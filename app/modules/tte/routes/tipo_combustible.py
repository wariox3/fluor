from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.tipo_combustible import TipoCombustible
from app.modules.tte.schemas.tipo_combustible import TipoCombustibleListResponse

router = APIRouter()


LISTA_TIPO_COMBUSTIBLE = ListaConfig(
    pk=TipoCombustible.codigo_tipo_combustible_pk,
    orden=[TipoCombustible.nombre.asc(), TipoCombustible.codigo_tipo_combustible_pk.asc()],
    filtros={
        "codigo_tipo_combustible_pk": Filtro(TipoCombustible.codigo_tipo_combustible_pk),
        "nombre": Filtro(TipoCombustible.nombre, "contiene"),
    },
    ordenables={
        "codigo_tipo_combustible_pk": TipoCombustible.codigo_tipo_combustible_pk,
        "nombre": TipoCombustible.nombre,
    },
)


@router.get("/lista", response_model=TipoCombustibleListResponse)
def lista(params: dict = Depends(LISTA_TIPO_COMBUSTIBLE.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_TIPO_COMBUSTIBLE, params)
