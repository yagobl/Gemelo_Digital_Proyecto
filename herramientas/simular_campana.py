"""Reproduce dos trimestres virtuales de ASC-01 con la biblioteca estándar."""
import csv
import json
import random
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from activo import generar, validar
from campo import comparar, trimestre
from campana import recuentos
from diagnostico import resumir


def guardar(destino, nombre, columnas, filas):
    with (destino / nombre).open("w", encoding="utf-8", newline="") as fichero:
        tabla = csv.writer(fichero, lineterminator="\n")
        tabla.writerow(columnas.split(","))
        tabla.writerows(filas)


def instrumentos(destino, lote):
    """Un patrón virtual ideal y un segundo instrumento con sesgo y ruido."""
    rng = random.Random(177)
    referencia, sensor = [], []
    for segundo, canales in lote["muestras"]:
        for tag, (patron, _, _) in canales.items():
            instante = lote["inicio"] + segundo
            referencia.append((instante, tag, patron))
            lectura = patron * (1.01 + rng.uniform(-0.02, 0.02))
            if tag == "motor.corriente" and 420 <= segundo < 450:
                lectura *= 1.08  # Deriva conocida de 30 segundos.
            if tag == "puerta.ciclos":
                lectura = patron
            sensor.append((instante, tag, round(lectura, 8)))
    for nombre, filas in (("referencia.csv", referencia), ("sensor.csv", sensor)):
        guardar(destino, nombre, "utc,tag,valor", filas)
    return comparar(destino / "sensor.csv", destino / "referencia.csv",
                    lote["inicio"], lote["inicio"] + 900)


def observar(lote, desgaste, carga, ambiente):
    for _, canales in lote["muestras"]:
        canales["motor.vibracion"][0] *= 1 + desgaste + carga
        canales["motor.corriente"][0] *= 1 + 0.15 * desgaste
        if "motor.temperatura" in canales:
            canales["motor.temperatura"][0] += 14 * desgaste + ambiente
    validar(lote)
    return resumir(lote)["escenarios"]["base"]


def ejecutar(destino):
    destino.mkdir(parents=True, exist_ok=True)
    rng = random.Random(20250630)
    dia = datetime(2025, 1, 1, tzinfo=timezone.utc)
    desgaste = 0.0
    jornadas, partes, historial = [], [], []
    while dia.month <= 6:
        fecha = dia.date().isoformat()
        ciclos = rng.randint(480, 950) if dia.weekday() < 5 else rng.randint(200, 520)
        jornadas.append((fecha, ciclos))
        lote = generar(int(dia.timestamp()))
        if not historial:
            contraste = instrumentos(destino, lote)
        carga = rng.uniform(-0.35, 0.35)
        ambiente = rng.uniform(-5, 5)
        diagnostico = observar(lote, desgaste, carga, ambiente)
        urgente = diagnostico["horas"] == 4
        # La ley de avería ignora el clasificador. Sorteo anterior a la intervención.
        fallo_latente = rng.random() < min(0.95, 0.005 + 0.35 * desgaste ** 3)
        intervencion = dia.month >= 4 and urgente
        reparacion = intervencion and rng.random() < 0.85
        averia = fallo_latente and not reparacion
        if intervencion:
            tipo = "alerta_confirmada" if fallo_latente else "alerta_descartada"
            partes.append((f"ALT-{fecha}", fecha, tipo))
        if averia:
            partes.append((f"AVE-{fecha}", fecha, "averia_imprevista"))
        historial.append((fecha, ciclos, desgaste, *diagnostico["entradas"].values(),
                          diagnostico["riesgo"], int(urgente), int(fallo_latente),
                          int(reparacion), int(averia)))
        desgaste = 0 if averia or reparacion else desgaste + ciclos * rng.uniform(0.00006, 0.00016)
        dia += timedelta(days=1)
    guardar(destino, "jornadas.csv", "fecha,ciclos", jornadas)
    guardar(destino, "partes.csv", "id,fecha,tipo", partes)
    guardar(destino, "pronosticos.csv",
            "fecha,ciclos_dia,desgaste,vibracion,temperatura,corriente,ciclos_ventana,riesgo,urgente,fallo_latente_24h,reparacion,averia_observada",
            historial)
    base, piloto = recuentos(destino / "jornadas.csv", destino / "partes.csv", "2025-01-01", "2025-04-01")
    kpi = trimestre(base["averias"], base["ciclos"], piloto["averias"], piloto["ciclos"],
                    piloto["descartadas"], piloto["confirmadas"] + piloto["descartadas"])
    pares = [(r[7], r[9]) for r in historial]
    matriz = {nombre: sum((p >= 0.75) == alerta and evento == etiqueta for p, evento in pares)
              for nombre, alerta, etiqueta in (("VP", True, 1), ("FP", True, 0),
                                                ("VN", False, 0), ("FN", False, 1))}
    informe = dict(origen="simulación", base=base, piloto=piloto, indicadores=kpi,
                   matriz_24h=matriz, brier=mean((p-y)**2 for p,y in pares), instrumentos=contraste)
    (destino / "resultados.json").write_bytes(
        (json.dumps(informe, indent=2, ensure_ascii=False) + "\n").encode())


if __name__ == "__main__":
    ejecutar(RAIZ / "evidencia" / "campana_simulada")
