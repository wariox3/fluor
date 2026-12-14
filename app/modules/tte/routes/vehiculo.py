from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import ahora_local
from app.modules.gen.models.tercero import Tercero
from app.modules.tte.models.aseguradora import Aseguradora
from app.modules.tte.models.color import Color
from app.modules.tte.models.linea import Linea
from app.modules.tte.models.marca import Marca
from app.modules.tte.models.satelital import Satelital
from app.modules.tte.models.tipo_carroceria import TipoCarroceria
from app.modules.tte.models.tipo_combustible import TipoCombustible
from app.modules.tte.models.vehiculo import Vehiculo
from app.modules.tte.schemas.vehiculo import VehiculoCreateRequest, VehiculoResponse

router = APIRouter()


@router.post("/nuevo", response_model=VehiculoResponse)
def nuevo(payload: VehiculoCreateRequest, db: Session = Depends(get_tenant_db), current_user: dict = Depends(get_current_user)):
    """Crea un vehículo o un remolque. El código del vehículo es la placa."""
    fks = [
        (Tercero, Tercero.codigo_tercero_pk, payload.codigo_poseedor_fk, "Poseedor no encontrado"),
        (Tercero, Tercero.codigo_tercero_pk, payload.codigo_propietario_fk, "Propietario no encontrado"),
        (Color, Color.codigo_color_pk, payload.codigo_color_fk, "Color no encontrado"),
        (Linea, Linea.codigo_linea_pk, payload.codigo_linea_fk, "Línea no encontrada"),
        (TipoCombustible, TipoCombustible.codigo_tipo_combustible_pk, payload.codigo_tipo_combustible_fk, "Tipo de combustible no encontrado"),
        (TipoCarroceria, TipoCarroceria.codigo_tipo_carroceria_pk, payload.codigo_tipo_carroceria_fk, "Tipo de carrocería no encontrado"),
        (Aseguradora, Aseguradora.codigo_aseguradora_pk, payload.codigo_aseguradora_fk, "Aseguradora no encontrada"),
        (Satelital, Satelital.codigo_satelital_pk, payload.codigo_satelital_fk, "Satelital no encontrado"),
    ]
    for modelo, columna, valor, mensaje in fks:
        if valor is not None and not db.query(modelo).filter(columna == valor).first():
            raise HTTPException(status_code=404, detail=mensaje)

    marca = db.query(Marca).filter(Marca.codigo_marca_pk == payload.codigo_marca_fk).first()
    if not marca:
        raise HTTPException(status_code=404, detail="Marca no encontrada")
    if bool(marca.remolque) != payload.remolque:
        raise HTTPException(status_code=422, detail="La marca es de remolque" if marca.remolque else "La marca no es de remolque")

    existe = db.query(Vehiculo.codigo_vehiculo_pk).filter(
        (Vehiculo.codigo_vehiculo_pk == payload.placa) | (Vehiculo.placa == payload.placa),
    ).first()
    if existe:
        raise HTTPException(status_code=409, detail=f"Ya existe un vehículo con la placa {payload.placa}")

    datos = payload.model_dump()
    datos["peso_bruto_vehicular"] = datos["peso_bruto_vehicular"] or 0
    if payload.remolque:
        datos["placa_remolque"] = payload.placa
    vehiculo = Vehiculo(
        **datos,
        codigo_vehiculo_pk=payload.placa,
        fecha=ahora_local().date(),
        estado_revisado=False,
    )

    db.add(vehiculo)
    db.commit()
    db.refresh(vehiculo)

    return vehiculo
