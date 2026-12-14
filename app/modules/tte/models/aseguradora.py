from sqlalchemy import Column, Integer, String
from app.core.tenant_database import Base


class Aseguradora(Base):
    __tablename__ = "tte_aseguradora"

    codigo_aseguradora_pk = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=True)
