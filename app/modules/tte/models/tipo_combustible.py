from sqlalchemy import Column, String
from app.core.tenant_database import Base


class TipoCombustible(Base):
    __tablename__ = "tte_tipo_combustible"

    codigo_tipo_combustible_pk = Column(String(20), primary_key=True, index=True)
    nombre = Column(String(50), nullable=True)
