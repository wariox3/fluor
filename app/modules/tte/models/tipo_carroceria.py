from sqlalchemy import Column, String
from app.core.tenant_database import Base


class TipoCarroceria(Base):
    __tablename__ = "tte_tipo_carroceria"

    codigo_tipo_carroceria_pk = Column(String(20), primary_key=True, index=True)
    nombre = Column(String(50), nullable=True)
