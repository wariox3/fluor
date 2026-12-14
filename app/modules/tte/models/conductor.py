from sqlalchemy import Boolean, Column, Date, Integer, String
from app.core.tenant_database import Base


class Conductor(Base):
    __tablename__ = "tte_conductor"

    codigo_conductor_pk = Column(Integer, primary_key=True, index=True)
    codigo_identificacion_fk = Column(String(3), nullable=True)
    codigo_rh_fk = Column(String(10), nullable=True)
    codigo_ciudad_fk = Column(String(20), nullable=True)
    codigo_ciudad_residencia_fk = Column(Integer, nullable=True)
    codigo_estado_civil_fk = Column(String(10), nullable=True)
    codigo_actividad_economica_fk = Column(String(10), nullable=True)
    codigo_vehiculo = Column(String(6), nullable=True)
    numero_identificacion = Column(String(20), nullable=True)
    nombre_corto = Column(String(150), nullable=True)
    nombre1 = Column(String(50), nullable=True)
    nombre2 = Column(String(50), nullable=True)
    apellido1 = Column(String(50), nullable=True)
    apellido2 = Column(String(50), nullable=True)
    alias = Column(String(100), nullable=True)
    direccion = Column(String(200), nullable=True)
    barrio = Column(String(150), nullable=True)
    telefono = Column(String(30), nullable=True)
    movil = Column(String(30), nullable=True)
    correo = Column(String(200), nullable=True)
    fecha_nacimiento = Column(Date, nullable=True)
    fecha_ingreso = Column(Date, nullable=True)
    fecha_retiro = Column(Date, nullable=True)
    numero_licencia = Column(String(100), nullable=True)
    categoria_licencia = Column(String(10), nullable=True)
    fecha_expedicion_licencia = Column(Date, nullable=True)
    fecha_vence_licencia = Column(Date, nullable=True)
    arl = Column(String(50), nullable=True)
    fecha_vence_arl = Column(Date, nullable=True)
    comentario = Column(String(2000), nullable=True)
    estado_inactivo = Column(Boolean, nullable=True, default=False)
    estado_revisado = Column(Boolean, nullable=True, default=False)
