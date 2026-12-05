"""Calidad por señal y diagnóstico de tracción en un dominio simulado."""
import json
import math
import random
from statistics import mean, variance
from activo import CANALES, calidad_lectura

FEATURES = ("vibracion", "temperatura", "corriente", "ciclos")


def perfiles(semilla, n):
    rng = random.Random(semilla)
    for _ in range(n):
        fallo = rng.random() < 0.18
        centros = (4.8, 56, 12, 18) if fallo else (2.5, 43, 11, 14)
        ruido = (1.1, 8, 2.4, 5)
        yield [max(0, rng.gauss(m, s)) for m, s in zip(centros, ruido)], int(fallo)


def calibrar():
    clases = [[], []]
    for x, y in perfiles(723, 6000):
        clases[y].append(x)
    return [(len(grupo)/6000, [(mean(col), variance(col)) for col in zip(*grupo)]) for grupo in clases]


PARAMETROS = calibrar()


def probabilidad(x):
    logs = [math.log(prior) - 0.5*sum(math.log(v) + (a-m)**2/v
            for a, (m, v) in zip(x, momentos)) for prior, momentos in PARAMETROS]
    return 1/(1+math.exp(max(-700, min(700, logs[0]-logs[1]))))


def decision(x):
    p = probabilidad(x)
    horas = 4 if p >= 0.75 else 24 if p >= 0.35 else 168
    return {"entradas": dict(zip(FEATURES, x)), "riesgo": p, "horas": horas,
            "prioridad": {4: "urgente", 24: "preferente", 168: "rutina"}[horas],
            "nodo": "motor"}


def resumir(lote):
    validos = {k: [] for k in CANALES}
    calidad = {k: {"fallo_q": 0, "fallo_sensor": 0, "fuera_rango": 0, "ausentes": 900//cfg[3]} for k,cfg in CANALES.items()}
    for _, muestra in lote["muestras"]:
        for k, lectura in muestra.items():
            v, q, coherencia = calidad_lectura(k, lectura, lote["version"])
            calidad[k]["ausentes"] -= 1
            if q == 1:
                calidad[k]["fallo_q"] += 1
            elif coherencia == 10:
                calidad[k]["fallo_sensor"] += 1
            elif coherencia in (20, 30):
                calidad[k]["fuera_rango"] += 1
            else:
                validos[k].append(v)
    cobertura = {k: len(v)/(900//CANALES[k][3]) for k, v in validos.items()}
    salida = {"inicio": lote["inicio"], "cobertura": cobertura, "calidad": calidad, "escenarios": {},
              "ultima_muestra": lote["inicio"] + lote["muestras"][-1][0] if lote["muestras"] else None}
    if min(cobertura.values()) < 0.95:
        salida["estado"] = "sin datos fiables"
        return salida
    def p95(tag):
        serie = sorted(validos[tag])
        return serie[math.ceil(0.95*len(serie))-1]
    ciclos = validos["puerta.ciclos"]
    if any(b < a for a, b in zip(ciclos, ciclos[1:])):
        salida["estado"] = "contador reiniciado"
        return salida
    v, t, a, c = p95("motor.vibracion"), mean(validos["motor.temperatura"]), p95("motor.corriente"), ciclos[-1]-ciclos[0]
    salida.update(estado="válido", posicion=validos["cabina.posicion"][-1],
                  escenarios={"base": decision([v,t,a,c]), "vibracion": decision([1.15*v,t,a,c]),
                              "trafico": decision([v,t,a,1.30*c])})
    return salida


def evaluar():
    pares = [(probabilidad(x), y) for x,y in perfiles(724, 2000)]
    prior = PARAMETROS[1][0]
    return {"perfiles": len(pares), "semilla": 724,
            "brier": mean((p-y)**2 for p,y in pares), "brier_constante": mean((prior-y)**2 for _,y in pares),
            "tp": sum(p>=0.75 and y==1 for p,y in pares), "fp": sum(p>=0.75 and y==0 for p,y in pares),
            "fn": sum(p<0.75 and y==1 for p,y in pares), "tn": sum(p<0.75 and y==0 for p,y in pares)}


if __name__ == "__main__":
    print(json.dumps(evaluar(), indent=2))
