from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.linea import Linea
from app.modules.tte.schemas.linea import LineaListResponse

router = APIRouter()


LISTA_LINEA = ListaConfig(
    pk=Linea.codigo_linea_pk,
    orden=[Linea.nombre.asc(), Linea.codigo_linea_pk.asc()],
    filtros={
        "codigo_linea_pk": Filtro(Linea.codigo_linea_pk),
        "nombre": Filtro(Linea.nombre, "contiene"),
        "codigo_marca_fk": Filtro(Linea.codigo_marca_fk),
    },
    ordenables={
        "codigo_linea_pk": Linea.codigo_linea_pk,
        "nombre": Linea.nombre,
    },
)


@router.get("/lista", response_model=LineaListResponse)
def lista(params: dict = Depends(LISTA_LINEA.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_LINEA, params)
