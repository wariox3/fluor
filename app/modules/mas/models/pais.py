from sqlalchemy import Boolean, Column, Integer, String, false
from app.core.master_database import Base


class Pais(Base):
    __tablename__ = "mas_pais"

    # Id fijo, igual al de torio: lo asigna el catálogo, no la base
    id              = Column(Integer, primary_key=True, autoincrement=False)
    nombre          = Column(String(50), nullable=False)
    codigo          = Column(String(10), nullable=True)  # ISO 3166-1 alfa-2
    estado_inactivo = Column(Boolean, nullable=False, default=False, server_default=false())
