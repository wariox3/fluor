from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

ENTERO_MAXIMO = 2147483647

# Un remolque no tiene motor ni documentos propios: estos datos solo se exigen al vehículo
REQUERIDOS_VEHICULO = (
    "codigo_linea_fk",
    "codigo_tipo_combustible_fk",
    "motor",
    "chasis",
    "serie",
    "peso_bruto_vehicular",
    "registro_nacional_carga",
    "numero_poliza",
    "fecha_vence_poliza",
    "fecha_vence_tecnicomecanica",
)


class VehiculoCreateRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    placa: str = Field(..., max_length=10, pattern=r"^[A-Za-z0-9]+$", description="También queda como código del vehículo")
    remolque: bool = Field(False, description=f"Si es false son obligatorios: {', '.join(REQUERIDOS_VEHICULO)}")
    placa_remolque: Optional[str] = Field(None, max_length=10, description="En un remolque se toma de la placa")
    codigo_poseedor_fk: int
    codigo_propietario_fk: int
    codigo_marca_fk: str = Field(..., min_length=1, max_length=20)
    codigo_color_fk: str = Field(..., min_length=1, max_length=20)
    codigo_linea_fk: Optional[str] = Field(None, max_length=20)
    codigo_tipo_combustible_fk: Optional[str] = Field(None, max_length=20)
    codigo_tipo_carroceria_fk: Optional[str] = Field(None, max_length=20)
    codigo_aseguradora_fk: Optional[int] = None
    configuracion: str = Field(..., min_length=1, max_length=20)
    modelo: int = Field(..., ge=1900, le=2100)
    modelo_repotenciado: Optional[int] = Field(None, ge=0, le=2100)
    numero_ejes: int = Field(..., ge=0, le=100)
    motor: Optional[str] = Field(None, max_length=50)
    chasis: Optional[str] = Field(None, max_length=50)
    serie: Optional[str] = Field(None, max_length=50)
    peso_vacio: int = Field(..., ge=0, le=ENTERO_MAXIMO)
    peso_bruto_vehicular: Optional[int] = Field(None, ge=0, le=ENTERO_MAXIMO)
    capacidad: int = Field(..., ge=0, le=ENTERO_MAXIMO)
    ancho: Optional[int] = Field(None, ge=0, le=ENTERO_MAXIMO)
    largo: Optional[int] = Field(None, ge=0, le=ENTERO_MAXIMO)
    alto: Optional[int] = Field(None, ge=0, le=ENTERO_MAXIMO)
    celular: Optional[str] = Field(None, max_length=30)
    registro_nacional_carga: Optional[str] = Field(None, max_length=50)
    numero_poliza: Optional[str] = Field(None, max_length=30)
    fecha_vence_poliza: Optional[date] = None
    numero_tecnicomecanica: Optional[str] = Field(None, max_length=100)
    fecha_vence_tecnicomecanica: Optional[date] = None
    codigo_satelital_fk: Optional[int] = None
    usuario_satelital: Optional[str] = Field(None, max_length=50)
    clave_satelital: Optional[str] = Field(None, max_length=50)
    comentario: Optional[str] = Field(None, max_length=2000)
    propio: bool = False
    estado_inactivo: bool = False

    @field_validator("placa", "placa_remolque")
    @classmethod
    def placa_en_mayuscula(cls, valor: Optional[str]) -> Optional[str]:
        return valor.upper() if valor else None

    @model_validator(mode="after")
    def validar_requeridos_vehiculo(self):
        if not self.remolque:
            faltantes = [campo for campo in REQUERIDOS_VEHICULO if getattr(self, campo) in (None, "")]
            if faltantes:
                raise ValueError(f"Para un vehículo que no es remolque debe enviar: {', '.join(faltantes)}")
        return self


class VehiculoResponse(BaseModel):
    codigo_vehiculo_pk: str
    placa: Optional[str] = None
    remolque: Optional[bool] = None
    placa_remolque: Optional[str] = None
    codigo_poseedor_fk: Optional[int] = None
    codigo_propietario_fk: Optional[int] = None
    codigo_marca_fk: Optional[str] = None
    codigo_color_fk: Optional[str] = None
    codigo_linea_fk: Optional[str] = None
    codigo_tipo_combustible_fk: Optional[str] = None
    codigo_tipo_carroceria_fk: Optional[str] = None
    codigo_aseguradora_fk: Optional[int] = None
    configuracion: Optional[str] = None
    modelo: Optional[int] = None
    modelo_repotenciado: Optional[int] = None
    numero_ejes: Optional[int] = None
    motor: Optional[str] = None
    chasis: Optional[str] = None
    serie: Optional[str] = None
    peso_vacio: Optional[int] = None
    peso_bruto_vehicular: Optional[int] = None
    capacidad: Optional[int] = None
    ancho: Optional[int] = None
    largo: Optional[int] = None
    alto: Optional[int] = None
    celular: Optional[str] = None
    registro_nacional_carga: Optional[str] = None
    numero_poliza: Optional[str] = None
    fecha_vence_poliza: Optional[date] = None
    numero_tecnicomecanica: Optional[str] = None
    fecha_vence_tecnicomecanica: Optional[date] = None
    fecha: Optional[date] = None
    codigo_satelital_fk: Optional[int] = None
    usuario_satelital: Optional[str] = None
    comentario: Optional[str] = None
    propio: Optional[bool] = None
    estado_inactivo: Optional[bool] = None
    estado_revisado: Optional[bool] = None

    model_config = {"from_attributes": True}
