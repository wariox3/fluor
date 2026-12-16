from sqlalchemy import Column, Integer, String
from app.core.tenant_database import Base


class TurProyecto(Base):
    __tablename__ = "tur_proyecto"

    codigo_proyecto_pk = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(250), nullable=False)
