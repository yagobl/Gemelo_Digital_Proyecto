"""Índices técnicos que se publican junto a la memoria."""
import csv
from pathlib import Path
from pypdf import PdfReader, PdfWriter

RAIZ = Path(__file__).resolve().parents[1]
DOC = RAIZ / "docs"
OUT = RAIZ / "entrega"

IMPLEMENTACION = {
    "activo":"activo.py", "pasarela":"pasarela.py", "plataforma":"archivo.py",
    "calidad":"diagnostico.py", "servicio":"archivo.py", "diagnóstico":"diagnostico.py",
    "maqueta":"maqueta.gltf", "órdenes":"archivo.py", "escenarios":"diagnostico.py",
    "puerta":"puerta.py", "archivo":"archivo.py", "despliegue":"compose.yaml",
    "explotación":"campo.py", "instrumentación":"campo.py",
}


def filas(nombre):
    source=(DOC/nombre).read_text(encoding="utf-8").splitlines()
    return [s.strip("|").split("|") for s in source if s.startswith("|REQ-")]


def fichas():
    resultados={r[0]:r[-1] for r in filas("verificacion.md")}
    reqs=filas("requisitos.md")
    if len(resultados)!=len(reqs) or set(resultados)!={r[0] for r in reqs}:
        raise ValueError("Identificadores de la matriz y de la especificación incompatibles")
    texto=["# Fichas individuales de requisitos", "",
           "El estado corresponde al ámbito indicado en cada ficha. La matriz cita el resultado observado. Los casos de campo tienen un procedimiento preparado y requieren la aceptación del mantenedor.", ""]
    with (OUT/"trazabilidad.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["id","capacidad","componente","implementacion","obligacion","prioridad","metodo","lugar","caso","estado","resultado"])
        for rid,cap,comp,enun,prior,met,caso in reqs:
            metodo,lugar=met.split(" en ",1)
            archivo=IMPLEMENTACION[comp]
            prueba="test_sistema.py" if caso not in ("compose","campo") else ("comprobar_despliegue.py" if caso=="compose" else "campo.py")
            estado="Propuesto para aceptación en campo" if caso=="campo" else "Verificado en "+lugar
            writer.writerow([rid,cap,comp,archivo,enun,prior,metodo,lugar,caso,estado,resultados[rid]])
            texto.extend([f"## {rid}", "", f"**Obligación.** {enun}", "",
                          f"- Origen y prioridad: {cap} del [CONOPS](conops.md), {prior.lower()}.",
                          f"- Componente asignado: {comp} ([{archivo}](../{archivo})).",
                          f"- Método y lugar: {metodo}, {lugar}.",
                          f"- Caso: [{caso}](../{prueba}).",
                          f"- Estado: {estado}.", f"- Resultado: {resultados[rid]}.", ""])
    (DOC/"fichas_requisitos.md").write_text("\n".join(texto),encoding="utf-8")


def separar(paginas):
    grupos = {"CONOPS":"01_CONOPS","Requisitos":"02_Requisitos","Diseño":"03_Diseno",
              "IF-01 · Pasarela":"04a_Interfaz_pasarela","IF-02 · Mantenimiento":"04b_Interfaz_mantenimiento",
              "IF-03 · Campaña":"04c_Interfaz_campana","Maqueta":"05_Maqueta",
              "Operación":"07_Despliegue","Verificación":"08_Verificacion","Sostenimiento":"09_Sostenimiento"}
    lector=PdfReader(OUT/"Memoria_tecnica_ASC01.pdf")
    coleccion={}
    for i,(grupo,titulo,*_) in enumerate(paginas,2):
        if grupo=="Modelos":
            nombre="06_"+titulo.split(" · ")[0]
        elif grupo in grupos:
            nombre=grupos[grupo]
        else:
            continue
        coleccion.setdefault(nombre,[]).append((i,titulo))
    carpeta=OUT/"entregables"
    carpeta.mkdir(exist_ok=True)
    for nombre,secciones in coleccion.items():
        w=PdfWriter()
        w.add_metadata({"/Title":"ASC-01 · "+nombre, "/Subject":"Entregable técnico UIE"})
        for idx,titulo in secciones:
            w.add_page(lector.pages[idx])
            w.add_outline_item(titulo,len(w.pages)-1)
        w.write(carpeta/(nombre+".pdf"))
