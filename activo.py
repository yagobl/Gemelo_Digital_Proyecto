"""Activo virtual y contrato del mensaje ASC-01/1."""
import math
import random

# Identificador, unidad, mínimo, máximo, periodo, nodo de la maqueta.
CANALES = {
    "motor.vibracion": ("mm/s RMS", 0, 25, 1, "motor"),
    "motor.corriente": ("A", 0, 45, 1, "motor"),
    "motor.temperatura": ("°C", -10, 110, 5, "motor"),
    "cabina.posicion": ("m", 0, 15, 5, "cabina"),
    "puerta.ciclos": ("ciclos", 0, 10000000, 5, "puerta"),
}


def calidad_lectura(tag, lectura, version):
    """Traduce el registro recibido a V/Q/K según la guía UIE."""
    valor, q = lectura[:2]
    k = lectura[2] if version == 2 else 0
    if version == 1:
        q = 1 - q
    minimo, maximo = CANALES[tag][1:3]
    if k == 0:
        if valor < minimo:
            k = 20
        elif valor > maximo:
            k = 30
        elif tag == "puerta.ciclos" and int(valor) != valor:
            k = 10
    return valor, q, k


def generar(inicio, modo="normal"):
    rng = random.Random(inicio)
    muestras = []
    for t in range(900):
        segundo = inicio + t
        viaje, fase = divmod(segundo, 60)
        # 20 segundos de movimiento con velocidad nula en ambos extremos.
        u = min(fase / 20, 1)
        posicion = 15 * (1 - math.cos(math.pi * u)) / 2
        if viaje % 2:
            posicion = 15 - posicion
        marcha = fase < 20
        valores = {
            "motor.vibracion": 1.1 + 1.3*marcha + rng.uniform(-0.15, 0.15),
            "motor.corriente": 4 + 8*marcha + rng.uniform(-0.4, 0.4),
            "motor.temperatura": 42 + 2*math.sin(2*math.pi*t/900) + rng.uniform(-0.2, 0.2),
            "cabina.posicion": posicion,
            "puerta.ciclos": (inicio % 31536000 + t) // 60,
        }
        if modo == "desgaste":
            valores["motor.vibracion"] *= 2.8
            valores["motor.temperatura"] += 18
        if modo == "corte":
            continue
        muestra = {k: [round(v, 3), 0, 0] for k, v in valores.items() if t % CANALES[k][3] == 0}
        muestras.append([t, muestra])
    return {"version": 2, "activo": "ASC-01", "inicio": inicio, "muestras": muestras}


def validar(lote):
    if not isinstance(lote, dict) or type(lote.get("version")) is not int or lote["version"] not in (1, 2) or lote.get("activo") != "ASC-01":
        raise ValueError("Activo o versión desconocidos")
    inicio = lote.get("inicio")
    if type(inicio) is not int or not 0 <= inicio < 4102444800 or inicio % 900:
        raise ValueError("Se requiere inicio UTC alineado a 900 s")
    filas = lote.get("muestras")
    if not isinstance(filas, list) or len(filas) > 900:
        raise ValueError("Número de muestras incorrecto")
    previo = -1
    for fila in filas:
        if not isinstance(fila, list) or len(fila) != 2:
            raise ValueError("Fila inválida")
        t, datos = fila
        if type(t) is not int or not previo < t < 900 or not isinstance(datos, dict):
            raise ValueError("Tiempo duplicado, desordenado o fuera de ventana")
        previo = t
        for tag, par in datos.items():
            if tag not in CANALES or t % CANALES[tag][3]:
                raise ValueError("Canal o cadencia incorrectos")
            if not isinstance(par, list) or len(par) != lote["version"] + 1:
                raise ValueError("Longitud incorrecta para la versión")
            v, q = par[:2]
            if lote["version"] == 2 and (type(par[2]) is not int or par[2] not in (0,10,20,30)):
                raise ValueError("Código K desconocido")
            if type(v) not in (int, float) or not math.isfinite(v) or type(q) is not int or q not in (0, 1):
                raise ValueError("Valor o calidad inválidos")
