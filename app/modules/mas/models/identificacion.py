from sqlalchemy import Column, ForeignKey, Integer, String
from app.core.master_database import Base


class Identificacion(Base):
    """Tipo de documento de identificación."""
    __tablename__ = "mas_identificacion"

    # Id fijo, igual al de torio: lo asigna el catálogo, no la base
    id              = Column(Integer, primary_key=True, autoincrement=False)
    nombre          = Column(String(50), nullable=False)
    abreviatura     = Column(String(10), nullable=True)
    codigo          = Column(String(10), nullable=True)  # DIAN
    orden           = Column(Integer, nullable=False, default=0, server_default="0")
    tipo_persona_id = Column(Integer, nullable=True)  # 1 jurídica, 2 natural
    pais_id         = Column(Integer, ForeignKey("mas_pais.id"), nullable=True, index=True)
