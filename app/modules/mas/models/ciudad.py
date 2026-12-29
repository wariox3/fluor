from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.core.master_database import Base
from app.modules.mas.models.estado import Estado


class Ciudad(Base):
    __tablename__ = "mas_ciudad"

    # Id fijo, igual al de torio: lo asigna el catálogo, no la base. No equivale a
    # gen_ciudad.codigo_ciudad_pk de las empresas.
    id        = Column(Integer, primary_key=True, autoincrement=False)
    nombre    = Column(String(50), nullable=False, index=True)
    codigo    = Column(String(10), nullable=True)  # DANE, texto para conservar el cero inicial
    estado_id = Column(Integer, ForeignKey("mas_estado.id"), nullable=False, index=True)

    estado = relationship(Estado)

    @property
    def estado_nombre(self) -> str:
        return self.estado.nombre
