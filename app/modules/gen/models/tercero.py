from sqlalchemy import Column, Date, Integer, String, Boolean, ForeignKey, false, true
from sqlalchemy.ext.hybrid import hybrid_property
from app.core.tenant_database import Base
from sqlalchemy.orm import relationship
from app.modules.gen.models.ciudad import Ciudad
from app.modules.gen.models.asesor import Asesor
from app.modules.gen.models.identificacion import Identificacion
from app.modules.gen.models.regimen import Regimen
from app.modules.gen.models.tipo_persona import TipoPersona
from app.modules.tte.models.condicion import Condicion

class Tercero(Base):
    __tablename__ = "gen_tercero"

    codigo_tercero_pk = Column(Integer, primary_key=True, index=True)
    codigo_identificacion_fk = Column(String(3), ForeignKey("gen_identificacion.codigo_identificacion_pk"))
    nombre_corto = Column(String)
    numero_identificacion = Column(String)
    digito_verificacion = Column(String(1), nullable=True)
    nombre_extendido = Column(String(500), nullable=True)
    codigo_tipo_persona_fk = Column(String(3), ForeignKey("gen_tipo_persona.codigo_tipo_persona_pk"), nullable=True)
    codigo_regimen_fk = Column(String(10), ForeignKey("gen_regimen.codigo_regimen_pk"), nullable=True)
    codigo_postal = Column(String(20), nullable=True)
    nombre1 = Column(String(50), nullable=True)
    nombre2 = Column(String(50), nullable=True)
    apellido1 = Column(String(50), nullable=True)
    apellido2 = Column(String(50), nullable=True)
    celular = Column(String(30), nullable=True)
    barrio = Column(String(80), nullable=True)
    comentario = Column(String(2000), nullable=True)
    usuario = Column(String(50), nullable=True)
    direccion = Column(String)
    telefono = Column(String)
    correo = Column(String)
    correo_factura_electronica = Column(String(1000), nullable=True)
    fecha_ingreso = Column(Date, nullable=True)
    critico = Column(Boolean)
    cliente = Column(Boolean)
    proveedor = Column(Boolean)
    empleado = Column(Boolean)
    prospecto = Column(Boolean)
    permanente = Column(Boolean)
    estado_inactivo = Column(Boolean)
    codigo_ciudad_fk = Column(Integer, ForeignKey("gen_ciudad.codigo_ciudad_pk"))
    codigo_forma_pago_fk = Column(String(10), nullable=True)
    codigo_asesor_fk = Column(Integer, ForeignKey("gen_asesor.codigo_asesor_pk"), nullable=True)
    codigo_condicion_fk = Column(Integer, ForeignKey("tte_condicion.codigo_condicion_pk"), nullable=True)
    codigo_operacion_fk = Column(String(20), nullable=True)
    guia_pago_credito = Column(Boolean, nullable=True, default=False)
    guia_pago_contado = Column(Boolean, nullable=True, default=False)
    guia_pago_destino = Column(Boolean, nullable=True, default=False)
    guia_pago_cortesia = Column(Boolean, nullable=True, default=False)
    guia_pago_recogida = Column(Boolean, nullable=True, default=False)
    ocultar_valores_guia = Column(Boolean, nullable=True, default=False)
    ocultar_valor_declarado = Column(Boolean, nullable=True, default=False)
    liquidar_guia_peso = Column(Boolean, nullable=False, default=True, server_default=true())
    liquidar_guia_unidad = Column(Boolean, nullable=False, default=False, server_default=false())

    identificacion = relationship(Identificacion, foreign_keys=[codigo_identificacion_fk])
    tipo_persona = relationship(TipoPersona, foreign_keys=[codigo_tipo_persona_fk], backref="terceros_tipo_persona_rel")
    regimen = relationship(Regimen, foreign_keys=[codigo_regimen_fk], backref="terceros_regimen_rel")
    ciudad = relationship(Ciudad, foreign_keys=[codigo_ciudad_fk], backref="terceros_ciudad_rel")
    asesor = relationship(Asesor, foreign_keys=[codigo_asesor_fk], backref="terceros_asesor_rel")
    condicion = relationship(Condicion, foreign_keys=[codigo_condicion_fk], backref="terceros_condicion_rel")

    @hybrid_property
    def ciudad_nombre(self):
        return self.ciudad.nombre if self.ciudad else None

    @hybrid_property
    def asesor_nombre(self):
        return self.asesor.nombre if self.asesor else None

    @hybrid_property
    def condicion_nombre(self):
        return self.condicion.nombre if self.condicion else None

    @hybrid_property
    def condicion_codigo_precio_fk(self):
        return self.condicion.codigo_precio_fk if self.condicion else None

    @hybrid_property
    def tipo_persona_nombre(self):
        return self.tipo_persona.nombre if self.tipo_persona else None

    @hybrid_property
    def regimen_nombre(self):
        return self.regimen.nombre if self.regimen else None
