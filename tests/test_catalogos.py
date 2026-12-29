import pytest

from app.modules.mas.cargar_catalogos import cargar_catalogos
from app.modules.mas.models.ciudad import Ciudad
from app.modules.mas.models.estado import Estado
from app.modules.mas.models.identificacion import Identificacion
from app.modules.mas.models.pais import Pais
from tests.conftest import auth_header, crear_usuario


@pytest.fixture
def catalogos(db):
    return cargar_catalogos(db)


def test_carga_completa_y_repetible(db, catalogos):
    assert catalogos == {
        "01_pais.json": (249, 0),
        "02_estado.json": (34, 0),
        "03_ciudad.json": (1123, 0),
        "04_identificacion.json": (9, 0),
    }
    assert set(cargar_catalogos(db).values()) == {(0, 0)}


def test_recarga_corrige_cambios_y_no_borra(db, catalogos):
    db.get(Ciudad, 1).nombre = "Otro nombre"
    db.add(Pais(id=9999, nombre="Agregado a mano"))
    db.commit()
    assert cargar_catalogos(db)["03_ciudad.json"] == (0, 1)
    assert db.get(Ciudad, 1).nombre == "Medellín"
    assert db.get(Pais, 9999) is not None


def test_ids_iguales_a_torio(db, catalogos):
    ciudades = {id: (c.nombre, c.codigo) for id in (1, 22, 1102, 1103, 1122) if (c := db.get(Ciudad, id))}
    assert ciudades == {
        1: ("Medellín", "05001"),
        22: ("Ciudad Bolívar", "05101"),
        1102: ("Mapiripana", "94663"),
        1103: ("San Felipe", "94883"),
        1122: ("Cumaribo", "99773"),
    }
    assert db.get(Pais, 46).codigo == "CO"
    assert db.get(Identificacion, 3).abreviatura == "CC"


def test_referencias_consistentes(db, catalogos):
    # SQLite no valida las FK por defecto
    paises = {p.id for p in db.query(Pais)}
    estados = {e.id: e for e in db.query(Estado)}
    assert all(e.pais_id in paises for e in estados.values())
    assert all(i.pais_id in paises for i in db.query(Identificacion))
    for ciudad in db.query(Ciudad):
        # El código DANE del municipio empieza por el del departamento
        assert ciudad.codigo is None or ciudad.codigo[:2] == estados[ciudad.estado_id].codigo


@pytest.mark.parametrize("catalogo", ["pais", "estado", "ciudad", "identificacion"])
def test_requieren_sesion(client, catalogo):
    assert client.get(f"/mas/{catalogo}/lista").status_code == 401


def test_identificacion_filtra_persona_natural(client, db, catalogos):
    headers = auth_header(crear_usuario(db))
    response = client.get("/mas/identificacion/lista", params={"tipo_persona_id": 2}, headers=headers)
    assert response.status_code == 200
    abreviaturas = [i["abreviatura"] for i in response.json()["items"]]
    assert abreviaturas == ["CC", "RC", "TI", "TE", "CE", "PA", "TDE"]


def test_listas_sin_tenant(client, db, catalogos):
    headers = auth_header(crear_usuario(db))

    def items(ruta, **params):
        response = client.get(f"/mas/{ruta}/lista", params=params, headers=headers)
        assert response.status_code == 200
        return response.json()["items"]

    assert len(items("pais", size=300)) == 249
    assert len(items("estado", pais_id=46)) == 33
    assert items("ciudad", estado_id=1, nombre="medell") == [
        {"id": 1, "nombre": "Medellín", "codigo": "05001", "estado_id": 1, "estado_nombre": "Antioquia"}
    ]
