"""Contrasta instrumentos sincronizados y calcula indicadores trimestrales."""
import argparse
import csv
import json
import math
from activo import CANALES
from campana import recuentos


def lecturas(ruta):
    salida = {}
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        campos = lector.fieldnames or []
        if not {"utc","tag","valor"} <= set(campos) or len(set(campos)) != len(campos):
            raise ValueError(f"{ruta}: se necesitan utc,tag,valor y cabeceras únicas")
        for r in lector:
            if None in r or any(not r[c] for c in ("utc","tag","valor")):
                raise ValueError(f"{ruta}, línea {lector.line_num}: registro incompleto")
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


def comparar(medido, referencia, inicio=None, fin=None):
    if (inicio is None) != (fin is None) or (inicio is not None and fin <= inicio):
        raise ValueError("Indique juntos inicio y fin exclusivo de una campaña de duración positiva")
    a,b = lecturas(medido), lecturas(referencia)
    filas = []
    for tag in CANALES:
        claves = [k for k in a.keys()|b.keys() if k[1]==tag]
        cobertura = {}
        if inicio is not None:
            paso = CANALES[tag][3]
            for instante, _ in claves:
                t = int(instante)
                if str(t) != instante or not inicio <= t < fin or t % paso:
                    raise ValueError(f"Lectura fuera de la rejilla UTC: {instante}, {tag}")
            esperadas = (fin-1)//paso - (inicio-1)//paso
            cobertura = {"esperadas": esperadas, "ausentes_en_ambos": esperadas-len(claves)}
        errores = [abs(a[k]-b[k]) for k in claves if k in a and k in b]
        excesos = sum(abs(a[k]-b[k]) > abs(b[k])*0.05*(1+1e-14) for k in claves if k in a and k in b)
        filas.append({"tag":tag, **cobertura, "parejas":len(errores), "sin_pareja":len(claves)-len(errores),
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
    med.add_argument("--inicio",type=int,help="Primer segundo UTC de la campaña")
    med.add_argument("--fin",type=int,help="Primer segundo UTC posterior a la campaña")
    exp=sub.add_parser("partes",help="Agrega dos trimestres naturales con exposición diaria completa")
    for nombre in ("jornadas","partes","base","piloto"):
        exp.add_argument(nombre)
    kpi=sub.add_parser("trimestre")
    for nombre in ("averias_base","ciclos_base","averias","ciclos","descartadas","revisadas"):
        kpi.add_argument(nombre,type=int)
    args=vars(p.parse_args())
    modo=args.pop("modo")
    try:
        if modo=="medidas":
            informe=comparar(**args)
        elif modo=="partes":
            base,piloto=recuentos(**args)
            kpis=trimestre(base["averias"],base["ciclos"],piloto["averias"],piloto["ciclos"],
                           piloto["descartadas"],piloto["confirmadas"]+piloto["descartadas"])
            informe={"base":base,"piloto":piloto,"indicadores":kpis}
        else:
            informe=trimestre(**args)
    except (ValueError,OSError) as exc:
        p.error(str(exc))
    print(json.dumps(informe,indent=2,ensure_ascii=False))
    if modo=="medidas" and any(not r["parejas"] or r["sin_pareja"] or r.get("ausentes_en_ambos",0) or r["fuera_tolerancia"] for r in informe):
        raise SystemExit(1)
