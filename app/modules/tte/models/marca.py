from sqlalchemy import Boolean, Column, String
from app.core.tenant_database import Base


class Marca(Base):
    __tablename__ = "tte_marca"

    codigo_marca_pk = Column(String(20), primary_key=True, index=True)
    nombre = Column(String(100), nullable=True)
    remolque = Column(Boolean, nullable=False, default=False)
