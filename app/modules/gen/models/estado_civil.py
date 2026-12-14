from sqlalchemy import Column, String
from app.core.tenant_database import Base


class EstadoCivil(Base):
    __tablename__ = "gen_estado_civil"

    codigo_estado_civil_pk = Column(String(10), primary_key=True, index=True)
    nombre = Column(String(50), nullable=True)
