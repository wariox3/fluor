"""Carga los catálogos de la Master DB desde catalogos/*.json.

Uso: python -m app.modules.mas.cargar_catalogos

Crea o actualiza por id y nunca borra, así que se puede repetir. Se corre después de
`alembic upgrade head`.
"""
import json
from pathlib import Path

from sqlalchemy.orm import Session

from app.core.master_database import SessionLocal
from app.modules.mas.models.ciudad import Ciudad
from app.modules.mas.models.estado import Estado
from app.modules.mas.models.identificacion import Identificacion
from app.modules.mas.models.pais import Pais

CATALOGOS_DIR = Path(__file__).resolve().parent / "catalogos"
MODELOS = {modelo.__name__: modelo for modelo in (Pais, Estado, Ciudad, Identificacion)}


def cargar_catalogos(db: Session) -> dict[str, tuple[int, int]]:
    """Carga todos los archivos en una sola transacción. Devuelve {archivo: (creados, actualizados)}."""
    resultado = {}
    # El número del archivo fija el orden: un catálogo va después de los que referencia por FK
    for archivo in sorted(CATALOGOS_DIR.glob("*.json")):
        contenido = json.loads(archivo.read_text(encoding="utf-8"))
        resultado[archivo.name] = _cargar(db, MODELOS[contenido["model"]], contenido["data"])
    db.commit()
    return resultado


def _cargar(db: Session, modelo, filas: list[dict]) -> tuple[int, int]:
    existentes = {registro.id: registro for registro in db.query(modelo)}
    creados = actualizados = 0
    for fila in filas:
        registro = existentes.get(fila["id"])
        if registro is None:
            db.add(modelo(**fila))
            creados += 1
            continue
        cambios = {campo: valor for campo, valor in fila.items() if getattr(registro, campo) != valor}
        for campo, valor in cambios.items():
            setattr(registro, campo, valor)
        actualizados += bool(cambios)
    db.flush()
    return creados, actualizados


def main() -> None:
    with SessionLocal() as db:
        for archivo, (creados, actualizados) in cargar_catalogos(db).items():
            print(f"{archivo}: {creados} creados, {actualizados} actualizados")


if __name__ == "__main__":
    main()
