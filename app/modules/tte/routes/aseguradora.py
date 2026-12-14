from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.aseguradora import Aseguradora
from app.modules.tte.schemas.aseguradora import AseguradoraListResponse

router = APIRouter()


LISTA_ASEGURADORA = ListaConfig(
    pk=Aseguradora.codigo_aseguradora_pk,
    orden=[Aseguradora.nombre.asc(), Aseguradora.codigo_aseguradora_pk.asc()],
    filtros={
        "codigo_aseguradora_pk": Filtro(Aseguradora.codigo_aseguradora_pk),
        "nombre": Filtro(Aseguradora.nombre, "contiene"),
    },
    ordenables={
        "codigo_aseguradora_pk": Aseguradora.codigo_aseguradora_pk,
        "nombre": Aseguradora.nombre,
    },
)


@router.get("/lista", response_model=AseguradoraListResponse)
def lista(params: dict = Depends(LISTA_ASEGURADORA.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_ASEGURADORA, params)
