"""Reproduce el análisis externo desde la instantánea de NY Open Data."""
import csv
import json
from collections import defaultdict
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
MESES = [f"2025-{m:02d}" for m in range(1, 7)]


def resumir(filas):
    horas = sum(float(f["_24_hour_total_hours"]) for f in filas)
    disponibles = sum(float(f["_24_hour_hours_available"]) for f in filas)
    imprevistas = sum(int(f["unscheduled_outages"]) for f in filas)
    return {
        "paradas_no_programadas": imprevistas,
        "paradas_programadas": sum(int(f["scheduled_outages"]) for f in filas),
        "horas_contabilizadas": round(horas, 3),
        "disponibilidad_pct": round(100 * disponibles / horas, 3),
        "no_programadas_por_1000_h": round(1000 * imprevistas / horas, 4),
    }


def analizar():
    equipos = defaultdict(dict)
    with (CARPETA / "mta_2025_S1.csv").open(encoding="utf-8-sig", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            serie, mes = fila["equipment_code"], fila["month"][:7]
            if mes not in MESES or mes in equipos[serie]:
                raise ValueError(f"Mes inesperado o duplicado: {serie}, {mes}")
            equipos[serie][mes] = fila
    completos = {k:v for k,v in equipos.items() if set(v) == set(MESES)}
    cohorte = {k:v for k,v in completos.items()
               if all(float(f["_24_hour_total_hours"]) > 0 for f in v.values())}
    def periodos(grupo):
        return {t:resumir([grupo[k][m] for k in sorted(grupo) for m in meses])
                for t,meses in (("T1", MESES[:3]), ("T2", MESES[3:]))}
    ejemplo = min(cohorte)
    return {"filas":sum(map(len,equipos.values())), "equipos":len(equipos),
            "excluidos_sin_seis_meses":len(equipos)-len(completos),
            "excluidos_con_mes_sin_exposicion":len(completos)-len(cohorte),
            "cohorte":len(cohorte), "trimestres":periodos(cohorte),
            "ejemplo_por_orden_de_codigo":ejemplo, "ejemplo":periodos({ejemplo:cohorte[ejemplo]})}


if __name__ == "__main__":
    print(json.dumps(analizar(), ensure_ascii=False, indent=2))
