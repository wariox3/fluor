from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import ahora_local
from app.modules.gen.models.ciudad import Ciudad as CiudadGeneral
from app.modules.gen.models.estado_civil import EstadoCivil
from app.modules.gen.models.identificacion import Identificacion
from app.modules.gen.models.tercero import Tercero
from app.modules.rhu.models.rh import Rh
from app.modules.tte.models.ciudad import Ciudad
from app.modules.tte.models.conductor import Conductor
from app.modules.tte.schemas.conductor import ConductorCreateRequest, ConductorResponse

router = APIRouter()

# Con estas identificaciones el tercero puede ser persona jurídica: el tipo de persona se define en el tercero
IDENTIFICACIONES_PERSONA_JURIDICA = ("NI", "TDE")


@router.post("/nuevo", response_model=ConductorResponse)
def nuevo(payload: ConductorCreateRequest, db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    """Crea el conductor y, si no existe un tercero con su número de identificación, también el tercero."""
    fks = [
        (Identificacion, Identificacion.codigo_identificacion_pk, payload.codigo_identificacion_fk, "Tipo de identificación no encontrado"),
        (Ciudad, Ciudad.codigo_ciudad_pk, payload.codigo_ciudad_fk, "Ciudad no encontrada"),
        (CiudadGeneral, CiudadGeneral.codigo_ciudad_pk, payload.codigo_ciudad_residencia_fk, "Ciudad de residencia no encontrada"),
        (EstadoCivil, EstadoCivil.codigo_estado_civil_pk, payload.codigo_estado_civil_fk, "Estado civil no encontrado"),
        (Rh, Rh.codigo_rh_pk, payload.codigo_rh_fk, "RH no encontrado"),
    ]
    for modelo, columna, valor, mensaje in fks:
        if valor is not None and not db.query(modelo).filter(columna == valor).first():
            raise HTTPException(status_code=404, detail=mensaje)

    existe = db.query(Conductor.codigo_conductor_pk).filter(
        Conductor.numero_identificacion == payload.numero_identificacion,
    ).first()
    if existe:
        raise HTTPException(status_code=409, detail=f"Ya existe un conductor con el número de identificación {payload.numero_identificacion}")

    datos = payload.model_dump()
    datos["fecha_ingreso"] = datos["fecha_ingreso"] or ahora_local().date()
    nombre_corto = " ".join(
        p for p in (payload.nombre1, payload.nombre2, payload.apellido1, payload.apellido2) if p
    )[:150]
    conductor = Conductor(**datos, nombre_corto=nombre_corto, estado_revisado=False)
    db.add(conductor)

    existe_tercero = db.query(Tercero.codigo_tercero_pk).filter(
        Tercero.numero_identificacion == payload.numero_identificacion,
    ).first()
    if not existe_tercero:
        es_natural = payload.codigo_identificacion_fk.upper() not in IDENTIFICACIONES_PERSONA_JURIDICA
        db.add(Tercero(
            codigo_identificacion_fk=payload.codigo_identificacion_fk,
            numero_identificacion=payload.numero_identificacion,
            codigo_tipo_persona_fk="N" if es_natural else None,
            codigo_ciudad_fk=payload.codigo_ciudad_residencia_fk,
            nombre_corto=nombre_corto,
            nombre1=payload.nombre1,
            nombre2=payload.nombre2,
            apellido1=payload.apellido1,
            apellido2=payload.apellido2,
            direccion=payload.direccion,
            # gen_tercero.barrio es más corto que tte_conductor.barrio
            barrio=payload.barrio[:80] if payload.barrio else None,
            telefono=payload.telefono,
            celular=payload.movil,
            correo=payload.correo,
            comentario=payload.comentario,
            cliente=False,
            proveedor=False,
            empleado=False,
            prospecto=False,
            permanente=False,
            critico=False,
            estado_inactivo=False,
            usuario=current_user["sub"],
        ))

    db.commit()
    db.refresh(conductor)

    return conductor
