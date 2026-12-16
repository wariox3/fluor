from sqlalchemy import Column, String
from app.core.tenant_database import Base


class TurCoordinador(Base):
    __tablename__ = "tur_coordinador"

    codigo_coordinador_pk = Column(String(20), primary_key=True, index=True)
    nombre = Column(String(120), nullable=True)
