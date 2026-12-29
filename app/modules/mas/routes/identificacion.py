from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.master_database import get_master_db
from app.core.security import get_current_user
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.mas.models.identificacion import Identificacion
from app.modules.mas.schemas.identificacion import IdentificacionListResponse

router = APIRouter()


LISTA_IDENTIFICACION = ListaConfig(
    pk=Identificacion.id,
    orden=[Identificacion.orden.asc(), Identificacion.id.asc()],
    filtros={
        "nombre": Filtro(Identificacion.nombre, "contiene"),
        "tipo_persona_id": Filtro(Identificacion.tipo_persona_id, descripcion="1 jurídica, 2 natural"),
        "pais_id": Filtro(Identificacion.pais_id),
    },
)


@router.get("/lista", response_model=IdentificacionListResponse)
def lista(
    params: dict = Depends(LISTA_IDENTIFICACION.params_lista),
    db: Session = Depends(get_master_db),
    current_user: dict = Depends(get_current_user),
):
    return paginar(db, LISTA_IDENTIFICACION, params)
