from sqlalchemy import Column, String
from app.core.tenant_database import Base


class Linea(Base):
    __tablename__ = "tte_linea"

    codigo_linea_pk = Column(String(20), primary_key=True, index=True)
    codigo_marca_fk = Column(String(20), nullable=True)
    nombre = Column(String(100), nullable=True)
