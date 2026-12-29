from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import relationship
from app.core.master_database import Base
from app.modules.mas.models.ciudad import Ciudad
from app.modules.mas.models.identificacion import Identificacion


class Perfil(Base):
    """Datos personales del usuario, independientes de cualquier empresa.

    Nombres, apellidos, número de identificación y correo están en auth_user.
    """
    __tablename__ = "per_perfil"

    id                  = Column(Integer, primary_key=True)
    usuario_id          = Column(Integer, ForeignKey("auth_user.id", ondelete="CASCADE"), nullable=False, unique=True)
    identificacion_id   = Column(Integer, ForeignKey("mas_identificacion.id"), nullable=True)
    fecha_nacimiento    = Column(Date, nullable=True)
    celular             = Column(String(20), nullable=True)
    ciudad_id           = Column(Integer, ForeignKey("mas_ciudad.id"), nullable=True)  # residencia
    direccion           = Column(String(120), nullable=True)
    barrio              = Column(String(100), nullable=True)
    resumen             = Column(Text, nullable=True)
    fecha_creacion      = Column(DateTime, nullable=False, server_default=func.now())
    fecha_actualizacion = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

    identificacion = relationship(Identificacion)
    ciudad = relationship(Ciudad)
