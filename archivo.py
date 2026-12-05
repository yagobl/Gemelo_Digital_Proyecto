"""Persistencia transaccional de capturas, estado digital y órdenes de trabajo."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import time
from contextlib import contextmanager

from activo import validar
from diagnostico import resumir


class Conflicto(ValueError):
    pass


@contextmanager
def conexion(ruta):
    db = sqlite3.connect(ruta, timeout=15)
    db.row_factory = sqlite3.Row
    try:
        with db:
            yield db
    finally:
        db.close()


def iniciar(ruta):
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    with conexion(ruta) as db:
        db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS lotes(inicio INTEGER PRIMARY KEY, huella TEXT, crudo TEXT,
            recibido REAL, informe TEXT);
        CREATE TABLE IF NOT EXISTS ordenes(inicio INTEGER PRIMARY KEY, nota TEXT NOT NULL,
            apertura REAL NOT NULL, hallazgo TEXT, cierre REAL);
        """)
        columnas = {fila[1] for fila in db.execute("PRAGMA table_info(ordenes)")}
        if "equipo" not in columnas:
            db.execute("ALTER TABLE ordenes ADD COLUMN equipo TEXT")
        if "prevista" not in columnas:
            db.execute("ALTER TABLE ordenes ADD COLUMN prevista INTEGER")


def ingerir(ruta, lote):
    validar(lote)
    raw = json.dumps(lote, sort_keys=True, separators=(",", ":"), allow_nan=False)
    huella = hashlib.sha256(raw.encode()).hexdigest()
    with conexion(ruta) as db:
        db.execute("BEGIN IMMEDIATE")
        anterior = db.execute("SELECT huella FROM lotes WHERE inicio=?", (lote["inicio"],)).fetchone()
        if anterior:
            if anterior[0] != huella:
                raise Conflicto("Existe otra captura en esta ventana")
            return False
        db.execute("INSERT INTO lotes VALUES(?,?,?,?,NULL)", (lote["inicio"], huella, raw, time.time()))
        informe = resumir(lote)
        db.execute("UPDATE lotes SET informe=? WHERE inicio=?", (json.dumps(informe), lote["inicio"]))
    return True


def estado(ruta, periodo, ahora=None):
    ahora = time.time() if ahora is None else ahora
    with conexion(ruta) as db:
        filas = db.execute("SELECT informe FROM lotes ORDER BY inicio DESC LIMIT 96").fetchall()
        recibido = db.execute("SELECT MAX(recibido) FROM lotes").fetchone()[0]
        ordenes = db.execute("SELECT * FROM ordenes ORDER BY apertura DESC LIMIT 96").fetchall()
    return {"ventanas": [json.loads(f[0]) for f in filas], "ordenes": [dict(f) for f in ordenes],
            "recibido": recibido, "enlace": "sin enlace" if recibido is None or ahora-recibido>=2*periodo else "en línea"}


def telemetria(ruta, inicio):
    with conexion(ruta) as db:
        fila = db.execute("SELECT crudo,huella FROM lotes WHERE inicio=?", (inicio,)).fetchone()
    if not fila:
        return None
    return {"huella": fila["huella"], "lote": json.loads(fila["crudo"])}


def registrar(ruta, inicio, texto, cerrar=False, prevista=None):
    if type(inicio) is not int or not isinstance(texto, str) or not 1 <= len(texto.strip()) <= 500:
        raise ValueError("Indique ventana y texto de 1 a 500 caracteres")
    with conexion(ruta) as db:
        db.execute("BEGIN IMMEDIATE")
        if cerrar:
            cursor = db.execute("UPDATE ordenes SET hallazgo=?, cierre=? WHERE inicio=? AND cierre IS NULL",
                                (texto.strip(), time.time(), inicio))
            if cursor.rowcount != 1:
                raise Conflicto("Se requiere una orden abierta")
        else:
            fila = db.execute("SELECT informe FROM lotes WHERE inicio=?", (inicio,)).fetchone()
            if not fila or not json.loads(fila[0])["escenarios"]:
                raise ValueError("La ventana carece de diagnóstico válido")
            base = json.loads(fila[0])["escenarios"]["base"]
            horas = base["horas"]
            maqueta = json.loads(Path(__file__).with_name("maqueta.gltf").read_text())
            pieza = next(n for n in maqueta["nodes"] if n["name"] == base["nodo"])
            equipo = pieza["extras"]["serie"] + " / " + pieza["extras"]["revision"]
            if prevista is None:
                prevista = inicio + 900 + 3600*horas
            if type(prevista) is not int or not inicio + 900 <= prevista < 4102444800:
                raise ValueError("Fecha prevista anterior al cierre de ventana o fuera de rango")
            try:
                db.execute("INSERT INTO ordenes(inicio,nota,apertura,prevista,equipo) VALUES(?,?,?,?,?)",
                           (inicio,texto.strip(),time.time(),prevista,equipo))
            except sqlite3.IntegrityError as exc:
                raise Conflicto("Esta ventana ya tiene expediente") from exc


def copiar(origen, destino):
    if not Path(origen).is_file() or Path(destino).exists():
        raise ValueError("Se necesita un origen existente y un destino nuevo")
    Path(destino).parent.mkdir(parents=True, exist_ok=True)
    with conexion(origen) as fuente, conexion(destino) as copia:
        fuente.backup(copia)
        if copia.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Copia inconsistente")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Copia o restaura una base en una ruta nueva")
    p.add_argument("origen")
    p.add_argument("destino")
    args = p.parse_args()
    copiar(args.origen, args.destino)
