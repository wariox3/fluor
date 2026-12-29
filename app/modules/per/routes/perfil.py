from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.master_database import get_master_db
from app.core.security import get_current_user_from_token
from app.modules.auth.models.user import User
from app.modules.mas.models.ciudad import Ciudad
from app.modules.mas.models.identificacion import Identificacion
from app.modules.per.models.perfil import Perfil
from app.modules.per.schemas.perfil import PerfilActualizarRequest, PerfilDetalleResponse

router = APIRouter()

PERSONA_NATURAL = 2  # mas_identificacion.tipo_persona_id
CAMPOS = tuple(PerfilActualizarRequest.model_fields)


def _usuario(db: Session, current_user: dict) -> User:
    """El usuario sale siempre del token: nadie consulta ni cambia un perfil ajeno."""
    user = db.query(User).filter(User.id == int(current_user["sub"])).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return user


def _perfil(db: Session, usuario_id: int) -> Perfil | None:
    return db.query(Perfil).filter(Perfil.usuario_id == usuario_id).first()


def _respuesta(user: User, perfil: Perfil | None) -> PerfilDetalleResponse:
    # Sin perfil guardado se responde vacío, no 404
    perfil = perfil or Perfil()
    valores = {campo: getattr(perfil, campo) for campo in CAMPOS}
    completos = sum(valor is not None for valor in valores.values())
    ciudad = perfil.ciudad
    return PerfilDetalleResponse(
        nombres=user.nombres,
        apellidos=user.apellidos,
        numero_identificacion=user.numero_identificacion,
        email=user.email,
        **valores,
        identificacion_nombre=perfil.identificacion.nombre if perfil.identificacion else None,
        ciudad_nombre=ciudad.nombre if ciudad else None,
        estado_id=ciudad.estado_id if ciudad else None,
        estado_nombre=ciudad.estado_nombre if ciudad else None,
        fecha_actualizacion=perfil.fecha_actualizacion,
        porcentaje_completo=round(completos * 100 / len(CAMPOS)),
    )


def _validar_catalogos(db: Session, cambios: dict) -> None:
    identificacion_id = cambios.get("identificacion_id")
    if identificacion_id is not None:
        identificacion = db.get(Identificacion, identificacion_id)
        if not identificacion or identificacion.tipo_persona_id != PERSONA_NATURAL:
            raise HTTPException(status_code=422, detail="Tipo de identificación no válido")
    ciudad_id = cambios.get("ciudad_id")
    if ciudad_id is not None and not db.get(Ciudad, ciudad_id):
        raise HTTPException(status_code=422, detail="Ciudad no válida")


def _guardar(db: Session, usuario_id: int, cambios: dict) -> Perfil:
    perfil = _perfil(db, usuario_id)
    if perfil is None:
        perfil = Perfil(usuario_id=usuario_id)
        db.add(perfil)
    for campo, valor in cambios.items():
        setattr(perfil, campo, valor)
    db.commit()
    db.refresh(perfil)
    return perfil


@router.get("/detalle", response_model=PerfilDetalleResponse)
def detalle(db: Session = Depends(get_master_db), current_user: dict = Depends(get_current_user_from_token)):
    user = _usuario(db, current_user)
    return _respuesta(user, _perfil(db, user.id))


@router.patch("/actualizar", response_model=PerfilDetalleResponse)
def actualizar(
    data: PerfilActualizarRequest,
    db: Session = Depends(get_master_db),
    current_user: dict = Depends(get_current_user_from_token),
):
    """Cambia solo los campos enviados y crea el perfil la primera vez."""
    user = _usuario(db, current_user)
    usuario_id = user.id
    cambios = data.model_dump(exclude_unset=True)
    if not cambios:
        return _respuesta(user, _perfil(db, usuario_id))

    _validar_catalogos(db, cambios)
    try:
        perfil = _guardar(db, usuario_id, cambios)
    except IntegrityError:
        # Otra petición creó el perfil al mismo tiempo: ahora existe y se actualiza
        db.rollback()
        perfil = _guardar(db, usuario_id, cambios)
    return _respuesta(user, perfil)
