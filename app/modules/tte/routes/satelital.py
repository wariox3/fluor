from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.satelital import Satelital
from app.modules.tte.schemas.satelital import SatelitalListResponse

router = APIRouter()


LISTA_SATELITAL = ListaConfig(
    pk=Satelital.codigo_satelital_pk,
    orden=[Satelital.nombre.asc(), Satelital.codigo_satelital_pk.asc()],
    filtros={
        "codigo_satelital_pk": Filtro(Satelital.codigo_satelital_pk),
        "nombre": Filtro(Satelital.nombre, "contiene"),
    },
    ordenables={
        "codigo_satelital_pk": Satelital.codigo_satelital_pk,
        "nombre": Satelital.nombre,
    },
)


@router.get("/lista", response_model=SatelitalListResponse)
def lista(params: dict = Depends(LISTA_SATELITAL.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_SATELITAL, params)
