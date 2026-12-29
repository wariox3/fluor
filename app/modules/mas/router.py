from fastapi import APIRouter
from .routes import credito_solicitud, configuracion, tenant, notificacion, user_tenant, user_tenant_configuracion, invitacion, tenant_despacho, pais, estado, ciudad, identificacion

router = APIRouter(
    prefix="/mas",
    include_in_schema=False,
)

router.include_router(credito_solicitud.router, prefix="/credito-solicitud", tags=["Master / Credito Solicitud"])
router.include_router(configuracion.router, prefix="/configuracion", tags=["Master / Configuracion"])
router.include_router(tenant.router, prefix="/tenant", tags=["Master / Tenant"])
router.include_router(notificacion.router, prefix="/notificacion", tags=["Master / Notificacion"])
router.include_router(user_tenant.router, prefix="/user-tenant", tags=["Master / User Tenant"])
router.include_router(user_tenant_configuracion.router, prefix="/user-tenant-configuracion", tags=["Master / User Tenant Configuracion"])
router.include_router(invitacion.router, prefix="/invitacion", tags=["Master / Invitacion"])
router.include_router(tenant_despacho.router, prefix="/tenant-despacho", tags=["Master / Tenant Despacho"])
router.include_router(pais.router, prefix="/pais", tags=["Master / Pais"])
router.include_router(estado.router, prefix="/estado", tags=["Master / Estado"])
router.include_router(ciudad.router, prefix="/ciudad", tags=["Master / Ciudad"])
router.include_router(identificacion.router, prefix="/identificacion", tags=["Master / Identificacion"])
