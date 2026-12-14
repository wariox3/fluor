from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.tte.models.color import Color
from app.modules.tte.schemas.color import ColorListResponse

router = APIRouter()


LISTA_COLOR = ListaConfig(
    pk=Color.codigo_color_pk,
    orden=[Color.nombre.asc(), Color.codigo_color_pk.asc()],
    filtros={
        "codigo_color_pk": Filtro(Color.codigo_color_pk),
        "nombre": Filtro(Color.nombre, "contiene"),
    },
    ordenables={
        "codigo_color_pk": Color.codigo_color_pk,
        "nombre": Color.nombre,
    },
)


@router.get("/lista", response_model=ColorListResponse)
def lista(params: dict = Depends(LISTA_COLOR.params_lista), db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    return paginar(db, LISTA_COLOR, params)
