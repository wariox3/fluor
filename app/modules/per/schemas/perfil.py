from datetime import date, datetime
from pydantic import BaseModel, Field, field_validator
from app.core.utils import ahora_local


class PerfilActualizarRequest(BaseModel):
    """Solo cambian los campos enviados; null o texto vacío borra el dato."""
    identificacion_id: int | None = None
    fecha_nacimiento: date | None = None
    celular: str | None = Field(None, max_length=20)
    ciudad_id: int | None = None
    direccion: str | None = Field(None, max_length=120)
    barrio: str | None = Field(None, max_length=100)
    resumen: str | None = Field(None, max_length=2000)

    @field_validator("celular", "direccion", "barrio", "resumen")
    @classmethod
    def vacio_es_nulo(cls, v: str | None) -> str | None:
        return (v.strip() or None) if v else None

    @field_validator("fecha_nacimiento")
    @classmethod
    def fecha_razonable(cls, v: date | None) -> date | None:
        if v and not date(1900, 1, 1) <= v <= ahora_local().date():
            raise ValueError("La fecha de nacimiento no es válida")
        return v


class PerfilDetalleResponse(BaseModel):
    # De auth_user: se cambian en /auth/user/actualizar
    nombres: str | None
    apellidos: str | None
    numero_identificacion: str | None
    email: str
    # De per_perfil
    identificacion_id: int | None = None
    identificacion_nombre: str | None = None
    fecha_nacimiento: date | None = None
    celular: str | None = None
    ciudad_id: int | None = None
    ciudad_nombre: str | None = None
    estado_id: int | None = None
    estado_nombre: str | None = None
    direccion: str | None = None
    barrio: str | None = None
    resumen: str | None = None
    fecha_actualizacion: datetime | None = None
    porcentaje_completo: int
