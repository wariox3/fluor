from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.marca import Marca
from app.modules.tte.schemas.marca import MarcaListResponse

router = APIRouter()


LISTA_MARCA = ListaConfig(
    pk=Marca.codigo_marca_pk,
    orden=[Marca.nombre.asc(), Marca.codigo_marca_pk.asc()],
    filtros={
        "codigo_marca_pk": Filtro(Marca.codigo_marca_pk),
        "nombre": Filtro(Marca.nombre, "contiene"),
        "remolque": Filtro(Marca.remolque),
    },
    ordenables={
        "codigo_marca_pk": Marca.codigo_marca_pk,
        "nombre": Marca.nombre,
    },
)


@router.get("/lista", response_model=MarcaListResponse)
def lista(params: dict = Depends(LISTA_MARCA.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_MARCA, params)
