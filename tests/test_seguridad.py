import re
import zlib

import httpx
import pytest

from app.core import backblaze
from app.core.backblaze import BackblazeB2
from app.core.pdf_template import _render_pdf_bytes
from app.core.security import create_refresh_token
from app.modules.auth.models.user import UserRole
from app.modules.mas.models.configuracion import Configuracion
from app.modules.mas.models.credito_solicitud import CreditoSolicitud
from tests.conftest import auth_header, crear_api_key, crear_usuario

ME = "/auth/seguridad/me"


# --- Refresh token ---

@pytest.mark.parametrize("medio", ["bearer", "cookie"])
def test_refresh_token_no_sirve_como_access_token(client, db, medio):
    user = crear_usuario(db)
    token = create_refresh_token({"sub": str(user.id), "email": user.email, "role": user.role.value})
    if medio == "bearer":
        response = client.get(ME, headers={"Authorization": f"Bearer {token}"})
    else:
        client.cookies.set("access_token", token)
        response = client.get(ME)
    assert response.status_code == 401


# --- Configuración global y solicitudes de crédito ---

@pytest.mark.parametrize("role,esperado", [
    (UserRole.admin, 200),
    (UserRole.control, 403),
    (UserRole.user, 403),
    (UserRole.employee, 403),
])
def test_solo_admin_cambia_la_tasa_de_interes(client, db, role, esperado):
    db.add(Configuracion(tasa_interes=10))
    db.commit()
    headers = auth_header(crear_usuario(db, role=role))
    assert client.patch("/mas/configuracion", json={"tasa_interes": 1}, headers=headers).status_code == esperado
    # Consultarla sigue abierto a cualquier usuario autenticado
    consulta = client.get("/mas/configuracion", headers=headers)
    assert consulta.status_code == 200
    assert consulta.json()["tasa_interes"] == (1 if esperado == 200 else 10)


def test_api_key_no_cambia_la_tasa_de_interes(client, db, tenant):
    headers = {"X-API-Key": crear_api_key(db, tenant)}
    assert client.patch("/mas/configuracion", json={"tasa_interes": 1}, headers=headers).status_code == 401


def test_solicitudes_de_credito_solo_del_dueno_o_admin(client, db):
    dueno = crear_usuario(db, email="dueno@example.com", role=UserRole.employee)
    otro = crear_usuario(db, email="otro@example.com", role=UserRole.employee)
    admin = crear_usuario(db, email="admin@example.com", role=UserRole.admin)
    solicitud = CreditoSolicitud(usuario_id=dueno.id, monto=1000, plazo=12)
    db.add(solicitud)
    db.commit()
    detalle = f"/mas/credito-solicitud/{solicitud.codigo_credito_solicitud_pk}"

    assert client.get(detalle, headers=auth_header(dueno)).status_code == 200
    assert client.get(detalle, headers=auth_header(admin)).status_code == 200
    assert client.get(detalle, headers=auth_header(otro)).status_code == 404

    lista = "/mas/credito-solicitud/lista"
    assert client.get(lista, headers=auth_header(otro)).status_code == 403
    assert client.get(lista, headers=auth_header(admin)).json()["total"] == 1


# --- Recursos externos en los PDF ---

def _contiene(pdf: bytes, texto: bytes) -> bool:
    if texto in pdf:
        return True
    for flujo in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", pdf, re.S):
        try:
            if texto in zlib.decompress(flujo[1]):
                return True
        except zlib.error:
            continue
    return False


def test_pdf_no_lee_archivos_del_servidor(tmp_path):
    secreto = tmp_path / "secreto.txt"
    secreto.write_text("SECRETO-DEL-SERVIDOR")
    pdf = _render_pdf_bytes(f'<link rel="attachment" href="{secreto.as_uri()}"><p>Hola</p>')
    assert pdf.startswith(b"%PDF")
    assert not _contiene(pdf, b"SECRETO-DEL-SERVIDOR")


def test_pdf_admite_recursos_incrustados():
    pdf = _render_pdf_bytes('<link rel="attachment" href="data:text/plain,INCRUSTADO"><p>Hola</p>')
    assert _contiene(pdf, b"INCRUSTADO")


# --- URL de descarga de Backblaze ---

@pytest.fixture
def b2(monkeypatch):
    """Cliente ya autorizado; las llamadas a B2 las responde `respuestas` y quedan en `llamadas`."""
    cliente = BackblazeB2()
    cliente.llamadas, cliente.respuestas = [], []

    def autorizar():
        cliente._api_url = "https://api.b2.test"
        cliente._download_url = "https://f000.b2.test"
        cliente._auth_token = "TOKEN-DE-LA-CUENTA"
        cliente._token_expires = float("inf")
        cliente._bucket_id = "bucket-1"

    def post(url, **kwargs):
        cliente.llamadas.append((url, kwargs["json"]))
        codigo, cuerpo = cliente.respuestas.pop(0)
        return httpx.Response(codigo, json=cuerpo, request=httpx.Request("POST", url))

    monkeypatch.setattr(cliente, "_authorize", autorizar)
    monkeypatch.setattr(backblaze.httpx, "post", post)
    monkeypatch.setattr(backblaze, "B2_BUCKET_NAME", "documentos")
    return cliente


def test_url_de_descarga_no_expone_el_token_de_la_cuenta(b2):
    b2.respuestas = [(200, {"authorizationToken": "token=archivo"})]
    url = b2.get_download_url("empresa/fichero/1.pdf")
    assert url == "https://f000.b2.test/file/documentos/empresa/fichero/1.pdf?Authorization=token%3Darchivo"
    endpoint, cuerpo = b2.llamadas[0]
    assert endpoint.endswith("/b2_get_download_authorization")
    assert cuerpo == {
        "bucketId": "bucket-1",
        "fileNamePrefix": "empresa/fichero/1.pdf",
        "validDurationInSeconds": 300,
    }


def test_url_de_descarga_reautoriza_una_vez_si_vence_el_token(b2):
    b2.respuestas = [(401, {}), (200, {"authorizationToken": "nuevo"})]
    assert b2.get_download_url("a/1.pdf").endswith("?Authorization=nuevo")


def test_url_de_descarga_falla_si_b2_la_niega(b2):
    b2.respuestas = [(401, {}), (401, {})]
    with pytest.raises(httpx.HTTPStatusError):
        b2.get_download_url("a/1.pdf")
