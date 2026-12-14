from fastapi import APIRouter
from .routes import prueba
from .routes import ciudad
from .routes import tercero
from .routes import item
from .routes import formato
from .routes import movimiento
from .routes import movimiento_tipo
from .routes import asesor
from .routes import sucursal
from .routes import enlace
from .routes import formato_imagen
from .routes import identificacion
from .routes import configuracion
from .routes import tipo_persona
from .routes import regimen
from .routes import log_accion
from .routes import estado_civil

router = APIRouter(
    prefix="/gen"
)

router.include_router(prueba.router,prefix="/prueba", tags=["General / Prueba"])
router.include_router(ciudad.router,prefix="/ciudad", tags=["General / Ciudad"])
router.include_router(tercero.router,prefix="/tercero", tags=["General / Tercero"])
router.include_router(item.router,prefix="/item", tags=["General / Item"])
router.include_router(movimiento.router,prefix="/movimiento", tags=["General / Movimiento"])
router.include_router(movimiento_tipo.router,prefix="/movimiento_tipo", tags=["General / Movimiento Tipo"])
router.include_router(formato.router,prefix="/formato", tags=["General / Formato"])
router.include_router(asesor.router,prefix="/asesor", tags=["General / Asesor"])
router.include_router(sucursal.router,prefix="/sucursal", tags=["General / Sucursal"])
router.include_router(enlace.router,prefix="/enlace", tags=["General / Enlace"])
router.include_router(formato_imagen.router,prefix="/formato-imagen", tags=["General / Formato Imagen"])
router.include_router(identificacion.router,prefix="/identificacion", tags=["General / Identificacion"])
router.include_router(configuracion.router,prefix="/configuracion", tags=["General / Configuracion"])
router.include_router(tipo_persona.router,prefix="/tipo-persona", tags=["General / Tipo Persona"])
router.include_router(regimen.router,prefix="/regimen", tags=["General / Regimen"])
router.include_router(log_accion.router,prefix="/log-accion", tags=["General / Log Accion"])
router.include_router(estado_civil.router,prefix="/estado-civil", tags=["General / Estado Civil"])
