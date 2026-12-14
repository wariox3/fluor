from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.tipo_carroceria import TipoCarroceria
from app.modules.tte.schemas.tipo_carroceria import TipoCarroceriaListResponse

router = APIRouter()


LISTA_TIPO_CARROCERIA = ListaConfig(
    pk=TipoCarroceria.codigo_tipo_carroceria_pk,
    orden=[TipoCarroceria.nombre.asc(), TipoCarroceria.codigo_tipo_carroceria_pk.asc()],
    filtros={
        "codigo_tipo_carroceria_pk": Filtro(TipoCarroceria.codigo_tipo_carroceria_pk),
        "nombre": Filtro(TipoCarroceria.nombre, "contiene"),
    },
    ordenables={
        "codigo_tipo_carroceria_pk": TipoCarroceria.codigo_tipo_carroceria_pk,
        "nombre": TipoCarroceria.nombre,
    },
)


@router.get("/lista", response_model=TipoCarroceriaListResponse)
def lista(params: dict = Depends(LISTA_TIPO_CARROCERIA.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_TIPO_CARROCERIA, params)
