from sqlalchemy import Column, Integer, String
from app.core.tenant_database import Base


class Satelital(Base):
    __tablename__ = "tte_satelital"

    codigo_satelital_pk = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=True)
    url = Column(String(250), nullable=True)
