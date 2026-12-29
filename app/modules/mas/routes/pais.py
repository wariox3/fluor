from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.master_database import get_master_db
from app.core.security import get_current_user
from app.core.utils import Filtro, ListaConfig, paginar
from app.modules.mas.models.pais import Pais
from app.modules.mas.schemas.pais import PaisListResponse

router = APIRouter()


LISTA_PAIS = ListaConfig(
    pk=Pais.id,
    orden=[Pais.nombre.asc(), Pais.id.asc()],
    filtros={
        "nombre": Filtro(Pais.nombre, "contiene"),
        "codigo": Filtro(Pais.codigo),
        "estado_inactivo": Filtro(Pais.estado_inactivo),
    },
    max_size=300,  # el catálogo completo de países cabe en una página
)


@router.get("/lista", response_model=PaisListResponse)
def lista(
    params: dict = Depends(LISTA_PAIS.params_lista),
    db: Session = Depends(get_master_db),
    current_user: dict = Depends(get_current_user),
):
    return paginar(db, LISTA_PAIS, params)
