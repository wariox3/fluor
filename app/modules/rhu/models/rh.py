from sqlalchemy import Column, String
from app.core.tenant_database import Base


class Rh(Base):
    __tablename__ = "rhu_rh"

    codigo_rh_pk = Column(String(10), primary_key=True, index=True)
    nombre = Column(String(80), nullable=False)
