from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.core.tenant_database import Base


class TurOperacion(Base):
    __tablename__ = "tur_operacion"

    codigo_operacion_pk = Column(Integer, primary_key=True, index=True)
    codigo_proyecto_fk = Column(Integer, ForeignKey("tur_proyecto.codigo_proyecto_pk"), nullable=False)
    nombre = Column(String(250), nullable=False)

    proyecto_rel = relationship("TurProyecto", foreign_keys=[codigo_proyecto_fk])
