"""Reduce la campaña pública a bloques completos y evalúa un predictor causal."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import mean, median

BASE = Path(__file__).resolve().parent
BLOQUES = BASE / "evidencia/puerta_minutos.csv"
RESULTADO = BASE / "evidencia/validacion_puerta.json"


def reducir(origen):
    bruto = origen.read_bytes().replace(b"\r\n", b"\n")
    huella = hashlib.sha256(bruto).hexdigest()
    with origen.open() as entrada, BLOQUES.open("w", newline="") as salida:
        lector = csv.DictReader(entrada, delimiter=";")
        writer = csv.writer(salida)
        writer.writerow(["minuto", "rodamiento_rev", "humedad_pct", "vibracion_db"])
        bloque = []
        total = 0
        invalidos = 0
        for fila in lector:
            valores = []
            for clave in ("ball-bearing", "humidity", "vibration"):
                try:
                    valores.append(float(fila[clave]))
                except ValueError:
                    valores.append(None)
                    invalidos += 1
            bloque.append(valores)
            total += 1
            if len(bloque) == 240:
                writer.writerow([total // 240 - 1, *(round(median(v for v in col if v is not None), 6) for col in zip(*bloque))])
                bloque.clear()
    return {"celdas_no_numericas": invalidos, "filas_fuente": total, "cola_descartada": len(bloque), "sha256_csv_lf": huella}


def evaluar(serie):
    # Predecir vibración del minuto siguiente usando la del minuto actual.
    corte = int(len(serie) * 0.7)
    x, y = serie[:corte - 1], serie[1:corte]
    mx, my = mean(x), mean(y)
    beta = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx)**2 for a in x)
    intercepto = my - beta * mx
    pares = list(zip(serie[corte:-1], serie[corte + 1:]))
    errores = [intercepto + beta * a - b for a, b in pares]
    return {"minutos": len(serie), "corte": corte, "pares_test": len(pares),
            "pendiente": beta, "intercepto": intercepto, "rango_cal_db": [min(x), max(x)],
            "rango_test_db": [min(serie[corte:]), max(serie[corte:])],
            "mae_db": mean(map(abs, errores)), "rmse_db": math.sqrt(mean(e*e for e in errores)),
            "sesgo_db": mean(errores), "max_abs_db": max(map(abs, errores)),
            "mae_persistencia_db": mean(abs(a-b) for a,b in pares)}


def serie_real():
    with BLOQUES.open() as entrada:
        return [float(r["vibracion_db"]) for r in csv.DictReader(entrada)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reducir", type=Path)
    args = parser.parse_args()
    origen = reducir(args.reducir) if args.reducir else {}
    informe = evaluar(serie_real())
    if origen:
        RESULTADO.write_text(json.dumps({**origen, **informe}, indent=2))
    print(json.dumps(informe, indent=2))
