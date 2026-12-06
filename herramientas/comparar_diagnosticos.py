"""Compara umbrales en dos años sintéticos independientes, en observación pasiva."""
import json
import random
from datetime import datetime, timedelta, timezone
from statistics import median

from simular_campana import RAIZ, generar, guardar, observar


def trayectoria(anio, semilla):
    rng = random.Random(semilla)
    reloj = random.Random(semilla + 100)
    dia = datetime(anio, 1, 1, tzinfo=timezone.utc)
    desgaste = 0.0
    while dia.year == anio:
        ciclos = rng.randint(480, 950) if dia.weekday() < 5 else rng.randint(200, 520)
        inicio = int(dia.timestamp())
        lectura = observar(generar(inicio), desgaste, rng.uniform(-0.35, 0.35), rng.uniform(-5, 5))
        fallo = rng.random() < min(0.95, 0.005 + 0.35 * desgaste ** 3)
        decision = inicio + 900
        evento = decision + reloj.randint(1, 86400) if fallo else None
        yield dict(decision_utc=decision, fallo_utc=evento, riesgo=lectura["riesgo"],
                   vibracion=lectura["entradas"]["vibracion"])
        desgaste = 0 if fallo else desgaste + ciclos * rng.uniform(0.00006, 0.00016)
        dia += timedelta(days=1)


def evaluar(filas, rasgo, umbral):
    vp = fp = fn = 0
    horas = []
    for fila in filas:
        alerta = fila[rasgo] >= umbral
        fallo = fila["fallo_utc"] is not None
        if alerta and fallo:
            vp += 1
            horas.append((fila["fallo_utc"] - fila["decision_utc"]) / 3600)
        elif alerta:
            fp += 1
        elif fallo:
            fn += 1
    return dict(umbral=umbral, vp=vp, fp=fp, fn=fn, vn=len(filas)-vp-fp-fn,
                fraccion_falsas=fp/(vp+fp) if vp+fp else None,
                sensibilidad=vp/(vp+fn) if vp+fn else None,
                preaviso_mediano_h=median(horas) if horas else None)


def ajustar(filas, rasgo, candidatos):
    # F1 equilibra precisión y sensibilidad. En empate se prefiere menos falsas alarmas.
    def criterio(umbral):
        m = evaluar(filas, rasgo, umbral)
        vp, fp, fn = (m[k] for k in ("vp", "fp", "fn"))
        return 2*vp/max(1, 2*vp+fp+fn), -fp, umbral
    return max(candidatos, key=criterio)


def ejecutar():
    destino = RAIZ / "evidencia" / "comparacion_traccion"
    destino.mkdir(exist_ok=True)
    ajuste = list(trayectoria(2027, 781))
    reglas = {"operativo": ("riesgo", 0.75),
              "riesgo_ajustado": ("riesgo", ajustar(ajuste, "riesgo", [i/100 for i in range(1, 100)])),
              "vibracion": ("vibracion", ajustar(ajuste, "vibracion", [i/10 for i in range(10, 101)]))}
    prueba = list(trayectoria(2028, 782))
    resultados = {}
    for nombre, filas in (("ajuste", ajuste), ("prueba", prueba)):
        guardar(destino, nombre+".csv", ",".join(filas[0]), [fila.values() for fila in filas])
        resultados[nombre] = {regla: evaluar(filas, rasgo, umbral)
                              for regla, (rasgo, umbral) in reglas.items()}
    (destino/"resultados.json").write_bytes((json.dumps(resultados, indent=2)+"\n").encode())


if __name__ == "__main__":
    ejecutar()
