from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.core.tenant_database import Base
from app.modules.gen.models.ciudad import Ciudad


class Puesto(Base):
    __tablename__ = "tur_puesto"

    codigo_puesto_pk = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(300))
    nombre_corto = Column(String(300))
    direccion = Column(String(80), nullable=True)
    telefono = Column(String(30), nullable=True)
    celular = Column(String(30), nullable=True)
    latitud = Column(Float, nullable=True)
    longitud = Column(Float, nullable=True)
    reinversion = Column(Boolean, nullable=False, default=False)
    codigo_ciudad_fk = Column(Integer, ForeignKey("gen_ciudad.codigo_ciudad_pk"), nullable=True)
    codigo_zona_fk = Column(String(20), ForeignKey("tur_zona.codigo_zona_pk"), nullable=True)
    codigo_subzona_fk = Column(String(20), ForeignKey("tur_subzona.codigo_subzona_pk"), nullable=True)
    codigo_area_fk = Column(String(20), ForeignKey("tur_area.codigo_area_pk"), nullable=True)
    codigo_subarea_fk = Column(String(10), ForeignKey("tur_subarea.codigo_subarea_pk"), nullable=True)
    codigo_tercero_fk = Column(Integer, ForeignKey("gen_tercero.codigo_tercero_pk"), nullable=True)
    codigo_operacion_fk = Column(Integer, ForeignKey("tur_operacion.codigo_operacion_pk"), nullable=True)
    codigo_coordinador_fk = Column(String(20), ForeignKey("tur_coordinador.codigo_coordinador_pk"), nullable=True)

    ciudad_rel = relationship(Ciudad, foreign_keys=[codigo_ciudad_fk])
    zona_rel = relationship("TurZona", foreign_keys=[codigo_zona_fk])
    subzona_rel = relationship("TurSubzona", foreign_keys=[codigo_subzona_fk])
    area_rel = relationship("TurArea", foreign_keys=[codigo_area_fk])
    subarea_rel = relationship("TurSubarea", foreign_keys=[codigo_subarea_fk])
    tercero_rel = relationship("Tercero", foreign_keys=[codigo_tercero_fk])
    operacion_rel = relationship("TurOperacion", foreign_keys=[codigo_operacion_fk])
    coordinador_rel = relationship("TurCoordinador", foreign_keys=[codigo_coordinador_fk])

    @property
    def ciudad_nombre(self) -> str | None:
        return self.ciudad_rel.nombre if self.ciudad_rel else None

    @property
    def zona_nombre(self) -> str | None:
        return self.zona_rel.nombre if self.zona_rel else None

    @property
    def subzona_nombre(self) -> str | None:
        return self.subzona_rel.nombre if self.subzona_rel else None

    @property
    def area_nombre(self) -> str | None:
        return self.area_rel.nombre if self.area_rel else None

    @property
    def subarea_nombre(self) -> str | None:
        return self.subarea_rel.nombre if self.subarea_rel else None

    @property
    def tercero_numero_identificacion(self) -> str | None:
        return self.tercero_rel.numero_identificacion if self.tercero_rel else None

    @property
    def tercero_nombre_corto(self) -> str | None:
        return self.tercero_rel.nombre_corto if self.tercero_rel else None

    @property
    def operacion_nombre(self) -> str | None:
        return self.operacion_rel.nombre if self.operacion_rel else None

    # El puesto no tiene proyecto propio: se toma el de su operación
    @property
    def codigo_proyecto_fk(self) -> int | None:
        return self.operacion_rel.codigo_proyecto_fk if self.operacion_rel else None

    @property
    def proyecto_nombre(self) -> str | None:
        if self.operacion_rel and self.operacion_rel.proyecto_rel:
            return self.operacion_rel.proyecto_rel.nombre
        return None

    @property
    def coordinador_nombre(self) -> str | None:
        return self.coordinador_rel.nombre if self.coordinador_rel else None
