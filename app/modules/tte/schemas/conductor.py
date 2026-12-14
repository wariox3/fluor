from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ConductorCreateRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    codigo_identificacion_fk: str = Field(..., min_length=1, max_length=3)
    numero_identificacion: str = Field(..., max_length=20, pattern=r"^[0-9]+$", description="Solo dígitos")
    nombre1: str = Field(..., min_length=1, max_length=50)
    nombre2: Optional[str] = Field(None, max_length=50)
    apellido1: str = Field(..., min_length=1, max_length=50)
    apellido2: Optional[str] = Field(None, max_length=50)
    alias: Optional[str] = Field(None, max_length=100)
    codigo_ciudad_fk: str = Field(..., min_length=1, max_length=20, description="Ciudad de transporte (/tte/ciudad)")
    codigo_ciudad_residencia_fk: int = Field(..., description="Ciudad de residencia (/gen/ciudad)")
    codigo_estado_civil_fk: str = Field(..., min_length=1, max_length=10)
    codigo_rh_fk: Optional[str] = Field(None, max_length=10)
    codigo_actividad_economica_fk: Optional[str] = Field(None, max_length=10)
    codigo_vehiculo: Optional[str] = Field(None, max_length=6)
    direccion: str = Field(..., min_length=1, max_length=200)
    barrio: Optional[str] = Field(None, max_length=150)
    telefono: str = Field(..., min_length=1, max_length=30)
    movil: str = Field(..., min_length=1, max_length=30)
    correo: Optional[str] = Field(None, max_length=200)
    fecha_nacimiento: date
    fecha_ingreso: Optional[date] = Field(None, description="Si no llega se usa la fecha actual")
    fecha_retiro: Optional[date] = None
    numero_licencia: str = Field(..., max_length=100, pattern=r"^[0-9]+$", description="Solo dígitos")
    categoria_licencia: str = Field(..., min_length=1, max_length=10)
    fecha_expedicion_licencia: date
    fecha_vence_licencia: date
    arl: str = Field(..., min_length=1, max_length=50)
    fecha_vence_arl: date
    comentario: Optional[str] = Field(None, max_length=2000)
    estado_inactivo: bool = False


class ConductorResponse(BaseModel):
    codigo_conductor_pk: int
    codigo_identificacion_fk: Optional[str] = None
    numero_identificacion: Optional[str] = None
    nombre_corto: Optional[str] = None
    nombre1: Optional[str] = None
    nombre2: Optional[str] = None
    apellido1: Optional[str] = None
    apellido2: Optional[str] = None
    alias: Optional[str] = None
    codigo_ciudad_fk: Optional[str] = None
    codigo_ciudad_residencia_fk: Optional[int] = None
    codigo_estado_civil_fk: Optional[str] = None
    codigo_rh_fk: Optional[str] = None
    codigo_actividad_economica_fk: Optional[str] = None
    codigo_vehiculo: Optional[str] = None
    direccion: Optional[str] = None
    barrio: Optional[str] = None
    telefono: Optional[str] = None
    movil: Optional[str] = None
    correo: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    fecha_ingreso: Optional[date] = None
    fecha_retiro: Optional[date] = None
    numero_licencia: Optional[str] = None
    categoria_licencia: Optional[str] = None
    fecha_expedicion_licencia: Optional[date] = None
    fecha_vence_licencia: Optional[date] = None
    arl: Optional[str] = None
    fecha_vence_arl: Optional[date] = None
    comentario: Optional[str] = None
    estado_inactivo: Optional[bool] = None
    estado_revisado: Optional[bool] = None

    model_config = {"from_attributes": True}
