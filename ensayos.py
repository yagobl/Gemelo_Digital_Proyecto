"""Genera evidencia cuantitativa del diseño a partir de los módulos desplegados."""
import json
from pathlib import Path
from statistics import mean, median
from activo import generar
from diagnostico import evaluar, perfiles, probabilidad, resumir
from puerta import evaluar as evaluar_puerta, serie_real


def resultados():
    escenarios = []
    for modo in ("normal", "desgaste", "corte"):
        lote = generar(900, modo)
        info = resumir(lote)
        escenarios.append({"modo":modo,"bytes_json":len(json.dumps(lote,separators=(",",":")).encode()),
                           "estado":info["estado"],"escenarios":info["escenarios"],"cobertura":info["cobertura"]})
    pares = [(probabilidad(x), y) for x,y in perfiles(724,2000)]
    umbrales = []
    for t in (0.25,0.35,0.5,0.65,0.75,0.9):
        tp=sum(p>=t and y==1 for p,y in pares)
        fp=sum(p>=t and y==0 for p,y in pares)
        fn=sum(p<t and y==1 for p,y in pares)
        umbrales.append({"umbral":t,"tp":tp,"fp":fp,"fn":fn,"precision":tp/(tp+fp),"sensibilidad":tp/(tp+fn)})
    bloques=serie_real()
    m=evaluar_puerta(bloques)
    residuos=[]
    for i in range(m["corte"]+1,len(bloques)):
        v=m["intercepto"]+m["pendiente"]*bloques[i-1]
        residuos.append({"minuto":i,"anterior":bloques[i-1],"observado":bloques[i],"estimado":v,"error":v-bloques[i]})
    errores=[abs(r["error"]) for r in residuos]
    cortes=[]
    for faltan in (0,8,9,10,18,180):
        lote=generar(900)
        for t, datos in lote["muestras"]:
            if t<5*faltan and "motor.temperatura" in datos:
                del datos["motor.temperatura"]
        s=resumir(lote)
        cortes.append({"faltan":faltan,"cobertura":s["cobertura"]["motor.temperatura"],"estado":s["estado"]})
    return {"escenarios":escenarios,"umbrales":umbrales,"diagnostico":evaluar(),"calidad":cortes,
            "puerta":{"mayores_errores":sorted(residuos,key=lambda r:-abs(r["error"]))[:5],
                      "mediana_absoluta":median(errores),"mae_sin_maximo":mean(sorted(errores)[:-1])}}


if __name__=="__main__":
    Path("evidencia/ensayos.json").write_text(json.dumps(resultados(),indent=2,ensure_ascii=False),encoding="utf-8")
