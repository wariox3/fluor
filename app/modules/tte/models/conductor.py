from sqlalchemy import Column, Date, Integer, String
from app.core.tenant_database import Base


class Conductor(Base):
    __tablename__ = "tte_conductor"

    codigo_conductor_pk = Column(Integer, primary_key=True, index=True)
    numero_identificacion = Column(String(20), nullable=True)
    nombre_corto = Column(String(150), nullable=True)
    telefono = Column(String(30), nullable=True)
    movil = Column(String(30), nullable=True)
    numero_licencia = Column(String(100), nullable=True)
    categoria_licencia = Column(String(10), nullable=True)
    fecha_vence_licencia = Column(Date, nullable=True)
