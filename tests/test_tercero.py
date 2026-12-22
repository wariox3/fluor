import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.security import get_current_user
from app.core.tenant_database import get_tenant_db
from app.core.utils import ahora_local, calcular_digito_verificacion
from app.main import app
from app.modules.gen.models.ciudad import Ciudad
from app.modules.gen.models.identificacion import Identificacion
from app.modules.gen.models.tercero import Tercero


@pytest.mark.parametrize("numero, digito", [
    ("800197268", "4"),  # DIAN
    ("899999068", "1"),  # Ecopetrol
    ("890903938", "8"),  # Bancolombia
    (" 800197268 ", "4"),
    ("AB123", None),
    ("1" * 16, None),
    ("", None),
    (None, None),
])
def test_calcular_digito_verificacion(numero, digito):
    assert calcular_digito_verificacion(numero) == digito


@pytest.fixture
def crear(client, monkeypatch):
    """Crea terceros con la ruta real sobre una base de empresa en memoria."""
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Tercero.metadata.create_all(engine)
    db = sessionmaker(bind=engine)()
    db.add(Identificacion(codigo_identificacion_pk="NI", nombre="NIT"))
    db.add(Ciudad(codigo_ciudad_pk=1, nombre="Medellín"))
    db.commit()
    monkeypatch.setitem(app.dependency_overrides, get_tenant_db, lambda: db)
    monkeypatch.setitem(app.dependency_overrides, get_current_user, lambda: {"sub": "1"})

    def _crear(**datos):
        respuesta = client.post("/gen/tercero/nuevo", json={
            "codigo_identificacion_fk": "NI",
            "numero_identificacion": "800197268",
            "codigo_ciudad_fk": 1,
            "nombre_corto": "CLIENTE",
            **datos,
        })
        assert respuesta.status_code == 200, respuesta.text
        return respuesta.json()

    yield _crear
    db.close()
    engine.dispose()


def test_nuevo_completa_dv_correo_y_fecha(crear):
    tercero = crear(correo="cliente@ejemplo.com")
    assert tercero["digito_verificacion"] == "4"
    assert tercero["correo_factura_electronica"] == "cliente@ejemplo.com"
    assert tercero["fecha_ingreso"] == ahora_local().date().isoformat()


def test_nuevo_respeta_lo_enviado(crear):
    tercero = crear(correo="cliente@ejemplo.com", correo_factura_electronica="fe@ejemplo.com", digito_verificacion="9")
    assert tercero["digito_verificacion"] == "9"
    assert tercero["correo_factura_electronica"] == "fe@ejemplo.com"


def test_nuevo_sin_correo(crear):
    assert crear()["correo_factura_electronica"] is None
