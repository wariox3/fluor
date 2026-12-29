from fastapi import APIRouter
from .routes import perfil

router = APIRouter(
    prefix="/per",
    include_in_schema=False,
)

router.include_router(perfil.router, prefix="/perfil", tags=["Persona / Perfil"])
