from datetime import date, timedelta

import pytest

from app.modules.mas.cargar_catalogos import cargar_catalogos
from app.modules.per.models.perfil import Perfil
from app.modules.per.routes import perfil as rutas
from tests.conftest import auth_header, crear_api_key, crear_usuario

DETALLE = "/per/perfil/detalle"
ACTUALIZAR = "/per/perfil/actualizar"

COMPLETO = {
    "identificacion_id": 3,
    "fecha_nacimiento": "1990-05-17",
    "celular": "3001234567",
    "ciudad_id": 1,
    "direccion": "Calle 1 # 2-3",
    "barrio": "Centro",
    "resumen": "Guarda de seguridad",
}


@pytest.fixture(autouse=True)
def catalogos(db):
    cargar_catalogos(db)


@pytest.fixture
def user(db):
    return crear_usuario(db, nombres="Ana", apellidos="Ruiz", numero_identificacion="123")


@pytest.fixture
def headers(user):
    return auth_header(user)


def test_detalle_sin_perfil_llega_vacio(client, db, headers):
    response = client.get(DETALLE, headers=headers)
    assert response.status_code == 200
    datos = response.json()
    assert datos["nombres"] == "Ana"
    assert datos["numero_identificacion"] == "123"
    assert all(datos[campo] is None for campo in COMPLETO)
    assert datos["porcentaje_completo"] == 0
    assert db.query(Perfil).count() == 0


def test_guarda_y_devuelve_nombres_de_catalogos(client, headers):
    response = client.patch(ACTUALIZAR, json=COMPLETO, headers=headers)
    assert response.status_code == 200
    datos = client.get(DETALLE, headers=headers).json()
    assert datos == response.json()
    assert {campo: datos[campo] for campo in COMPLETO} == COMPLETO
    assert datos["identificacion_nombre"] == "Cédula de ciudadanía"
    assert (datos["ciudad_nombre"], datos["estado_id"], datos["estado_nombre"]) == ("Medellín", 1, "Antioquia")
    assert datos["porcentaje_completo"] == 100


def test_cambia_solo_lo_enviado_y_null_borra(client, db, headers):
    client.patch(ACTUALIZAR, json=COMPLETO, headers=headers)
    datos = client.patch(ACTUALIZAR, json={"barrio": " Laureles ", "celular": None, "resumen": "  "}, headers=headers).json()
    assert datos["barrio"] == "Laureles"
    assert datos["celular"] is None
    assert datos["resumen"] is None
    assert datos["direccion"] == COMPLETO["direccion"]
    assert datos["porcentaje_completo"] == 71
    assert db.query(Perfil).count() == 1


@pytest.mark.parametrize("cambio", [
    {"identificacion_id": 6},  # NIT: persona jurídica
    {"identificacion_id": 999},
    {"ciudad_id": 99999},
    {"fecha_nacimiento": (date.today() + timedelta(days=2)).isoformat()},
    {"fecha_nacimiento": "1800-01-01"},
    {"celular": "3" * 21},
    {"resumen": "a" * 2001},
])
def test_rechaza_datos_invalidos(client, db, headers, cambio):
    assert client.patch(ACTUALIZAR, json=cambio, headers=headers).status_code == 422
    assert db.query(Perfil).count() == 0


def test_cada_usuario_solo_ve_y_cambia_su_perfil(client, db, user, headers):
    client.patch(ACTUALIZAR, json=COMPLETO, headers=headers)
    otro = crear_usuario(db, email="otro@example.com")
    client.patch(ACTUALIZAR, json={"usuario_id": user.id, "barrio": "Otro"}, headers=auth_header(otro))
    ajeno = client.get(DETALLE, params={"usuario_id": user.id}, headers=auth_header(otro)).json()
    assert (ajeno["email"], ajeno["barrio"], ajeno["celular"]) == ("otro@example.com", "Otro", None)
    assert client.get(DETALLE, headers=headers).json()["barrio"] == COMPLETO["barrio"]


def test_exige_sesion_de_usuario(client, db, tenant):
    for headers in ({}, {"X-API-Key": crear_api_key(db, tenant)}):
        assert client.get(DETALLE, headers=headers).status_code == 401
        assert client.patch(ACTUALIZAR, json={"barrio": "X"}, headers=headers).status_code == 401


def test_creacion_simultanea_no_falla(client, db, user, headers, monkeypatch):
    client.patch(ACTUALIZAR, json={"barrio": "Primero"}, headers=headers)
    original, llamadas = rutas._perfil, []

    def perfil_tardio(sesion, usuario_id):
        # La primera consulta aún no ve el perfil que creó la otra petición
        llamadas.append(usuario_id)
        return None if len(llamadas) == 1 else original(sesion, usuario_id)

    monkeypatch.setattr(rutas, "_perfil", perfil_tardio)
    response = client.patch(ACTUALIZAR, json={"celular": "300"}, headers=headers)
    assert response.status_code == 200
    assert (response.json()["barrio"], response.json()["celular"]) == ("Primero", "300")
    assert db.query(Perfil).count() == 1
