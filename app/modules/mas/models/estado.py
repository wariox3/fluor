from sqlalchemy import Column, ForeignKey, Integer, String
from app.core.master_database import Base


class Estado(Base):
    """Departamento de Colombia o estado/provincia de otro país."""
    __tablename__ = "mas_estado"

    # Id fijo, igual al de torio: lo asigna el catálogo, no la base
    id      = Column(Integer, primary_key=True, autoincrement=False)
    nombre  = Column(String(50), nullable=False)
    codigo  = Column(String(10), nullable=True)  # DANE, texto para conservar el cero inicial
    pais_id = Column(Integer, ForeignKey("mas_pais.id"), nullable=False, index=True)
