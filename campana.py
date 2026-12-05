"""Recuentos auditables de un único ascensor, a partir de jornadas y partes."""
import csv
from datetime import date, timedelta


def filas(ruta, columnas):
    with open(ruta, encoding="utf-8-sig", newline="") as fichero:
        lector = csv.DictReader(fichero)
        cabecera = lector.fieldnames or []
        if not set(columnas) <= set(cabecera) or len(set(cabecera)) != len(cabecera):
            raise ValueError(f"{ruta}: se requieren columnas {', '.join(columnas)}")
        for fila in lector:
            if None in fila or any(not (fila[c] or "").strip() for c in columnas):
                raise ValueError(f"{ruta}, línea {lector.line_num}: registro incompleto")
            yield {c: fila[c].strip() for c in columnas}


def fin_trimestre(inicio):
    if inicio.day != 1 or inicio.month not in (1, 4, 7, 10):
        raise ValueError("Cada periodo empieza el primer día de un trimestre natural")
    if inicio.month == 10:
        return date(inicio.year + 1, 1, 1)
    return date(inicio.year, inicio.month + 3, 1)


def recuentos(jornadas, partes, base, piloto):
    inicios = [date.fromisoformat(x) for x in (base, piloto)]
    limites = [(dia, fin_trimestre(dia)) for dia in inicios]
    if limites[0][1] > limites[1][0]:
        raise ValueError("El trimestre base debe preceder al piloto")

    resumen = [{"desde": a.isoformat(), "hasta_exclusivo": b.isoformat(), "ciclos": 0,
                "averias": 0, "descartadas": 0, "confirmadas": 0, "pendientes": 0}
               for a, b in limites]
    def periodo(dia):
        for i, (a, b) in enumerate(limites):
            if a <= dia < b:
                return i
        raise ValueError(f"Fecha fuera de ambos trimestres: {dia}")

    dias = set()
    for fila in filas(jornadas, ["fecha", "ciclos"]):
        dia = date.fromisoformat(fila["fecha"])
        ciclos = int(fila["ciclos"])
        if dia in dias or ciclos < 0:
            raise ValueError(f"Jornada repetida o ciclos negativos: {dia}")
        dias.add(dia)
        resumen[periodo(dia)]["ciclos"] += ciclos
    for inicio, fin in limites:
        dia = inicio
        while dia < fin:
            if dia not in dias:
                raise ValueError(f"Falta la exposición de la jornada {dia}")
            dia += timedelta(days=1)

    vistos = set()
    tipos = {"averia_imprevista": "averias", "alerta_descartada": "descartadas",
             "alerta_confirmada": "confirmadas", "alerta_pendiente": "pendientes"}
    for fila in filas(partes, ["id", "fecha", "tipo"]):
        if fila["id"] in vistos or fila["tipo"] not in tipos:
            raise ValueError(f"Parte duplicado o tipo desconocido: {fila['id']}")
        vistos.add(fila["id"])
        resumen[periodo(date.fromisoformat(fila["fecha"]))][tipos[fila["tipo"]]] += 1
    return resumen
