from sqlalchemy import Column, Integer, String
from app.core.tenant_database import Base


class Vehiculo(Base):
    __tablename__ = "tte_vehiculo"

    codigo_vehiculo_pk = Column(String(20), primary_key=True, index=True)
    placa = Column(String(10), nullable=True)
    codigo_satelital_fk = Column(Integer, nullable=True)
    usuario_satelital = Column(String(50), nullable=True)
    clave_satelital = Column(String(50), nullable=True)
