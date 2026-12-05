"""Contrasta instrumentos sincronizados y calcula indicadores trimestrales."""
import argparse
import csv
import json
import math
from activo import CANALES


def lecturas(ruta):
    salida = {}
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            clave = (r["utc"], r["tag"])
            valor = float(r["valor"])
            if clave in salida or clave[1] not in CANALES or not math.isfinite(valor):
                raise ValueError(f"Lectura inválida o repetida: {clave}")
            if "q" in r:
                # El CSV v1 conserva validez positiva; v2 usa Q=0 y K=0.
                q_correcta = "0" if "k" in r else "1"
                if r["q"] != q_correcta or r.get("k","0") != "0":
                    raise ValueError(f"Lectura sin calidad suficiente para certificar: {clave}")
            salida[clave] = valor
    return salida


def comparar(medido, referencia):
    a,b = lecturas(medido), lecturas(referencia)
    filas = []
    for tag in CANALES:
        claves = [k for k in a.keys()|b.keys() if k[1]==tag]
        errores = [abs(a[k]-b[k]) for k in claves if k in a and k in b]
        excesos = sum(abs(a[k]-b[k]) > abs(b[k])*0.05 for k in claves if k in a and k in b)
        filas.append({"tag":tag, "parejas":len(errores), "sin_pareja":len(claves)-len(errores),
                      "fuera_tolerancia":excesos, "max_error_absoluto":max(errores,default=None)})
    return filas


def trimestre(averias_base,ciclos_base,averias,ciclos,descartadas,revisadas):
    if min(averias_base,ciclos_base,averias,ciclos,descartadas,revisadas)<0 or descartadas>revisadas:
        raise ValueError("Recuentos incoherentes")
    reduccion = 1-(averias/ciclos)/(averias_base/ciclos_base) if ciclos and ciclos_base and averias_base else None
    falsas = descartadas/revisadas if revisadas else None
    return {"reduccion":reduccion, "fraccion_falsas":falsas,
            "objetivos": None if None in (reduccion,falsas) else reduccion>=0.2-1e-12 and falsas<0.1}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="modo",required=True)
    med=sub.add_parser("medidas")
    med.add_argument("medido")
    med.add_argument("referencia")
    kpi=sub.add_parser("trimestre")
    for nombre in ("averias_base","ciclos_base","averias","ciclos","descartadas","revisadas"):
        kpi.add_argument(nombre,type=int)
    args=vars(p.parse_args())
    modo=args.pop("modo")
    informe=comparar(**args) if modo=="medidas" else trimestre(**args)
    print(json.dumps(informe,indent=2,ensure_ascii=False))
    if modo=="medidas" and any(not r["parejas"] or r["sin_pareja"] or r["fuera_tolerancia"] for r in informe):
        raise SystemExit(1)
