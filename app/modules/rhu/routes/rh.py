from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.rhu.models.rh import Rh
from app.modules.rhu.schemas.rh import RhListResponse

router = APIRouter()


LISTA_RH = ListaConfig(
    pk=Rh.codigo_rh_pk,
    orden=[Rh.nombre.asc(), Rh.codigo_rh_pk.asc()],
    filtros={
        "codigo_rh_pk": Filtro(Rh.codigo_rh_pk),
        "nombre": Filtro(Rh.nombre, "contiene"),
    },
    ordenables={
        "codigo_rh_pk": Rh.codigo_rh_pk,
        "nombre": Rh.nombre,
    },
)


@router.get("/lista", response_model=RhListResponse)
def lista(params: dict = Depends(LISTA_RH.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_RH, params)
