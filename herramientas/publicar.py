"""Compila la memoria técnica en PDF. Dependencia editorial: reportlab."""
from pathlib import Path
import csv
import json
import math
import re
import sys
import textwrap
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from activo import generar
from puerta import serie_real

DOC=ROOT/"docs"
OUT=ROOT/"entrega"
OUT.mkdir(exist_ok=True)
VERDE="#164C46"
TINTA="#173335"
COBRE="#AC562C"
GRIS="#536766"
PAPEL="#FAFAF6"
MINT="#E5EFEB"
W,H=A4
E=json.loads((ROOT/"evidencia/ensayos.json").read_text(encoding="utf-8"))
P=json.loads((ROOT/"evidencia/validacion_puerta.json").read_text())


def color(s):
    return colors.HexColor(s)


def texto(c,x,y,s,size=11,fuente="Helvetica",tinta=TINTA):
    c.setFillColor(color(tinta))
    c.setFont(fuente,size)
    c.drawString(x,y,str(s))


def estilo(nombre,size,alto,fuente="Helvetica",tinta=TINTA):
    return ParagraphStyle(nombre,fontName=fuente,fontSize=size,leading=alto,
                          textColor=color(tinta),alignment=TA_LEFT,splitLongWords=True)


def limpiar(s):
    s=re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",lambda m:m.group(1)+" ("+m.group(2)+")",s)
    return escape(s.replace("**","").replace("`","").replace("→"," a ").replace("π","pi").replace("−","-"))


def par(c,x,y,s,ancho,size=11,leading=16,fuente="Helvetica",tinta=TINTA):
    p=Paragraph(limpiar(s),estilo("p",size,leading,fuente,tinta))
    _,h=p.wrap(ancho,700)
    p.drawOn(c,x,y-h)
    return y-h-9


def tabla(c,x,y,filas,ancho):
    cols=len(filas[0])
    pesos=[max(5,min(38,max(len(str(f[i])) for f in filas)**0.86)) for i in range(cols)]
    anchuras=[ancho*p/sum(pesos) for p in pesos]
    fs=9.4 if cols<5 else 8.5
    datos=[[Paragraph(limpiar(str(cell)),estilo("celda",fs,fs+3,"Helvetica-Bold" if i==0 else "Helvetica","#FFFFFF" if i==0 else TINTA))
            for cell in f] for i,f in enumerate(filas)]
    t=Table(datos,colWidths=anchuras)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),color(VERDE)),
                           ("ROWBACKGROUNDS",(0,1),(-1,-1),[color("#F0F5F1"),colors.white]),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),
                           ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    _,h=t.wrap(ancho,H)
    t.drawOn(c,x,y-h)
    return y-h-12


def leer(nombre):
    lineas=(DOC/(nombre+".md")).read_text(encoding="utf8").strip().splitlines()
    secciones=[]
    for linea in lineas:
        if linea.startswith("# "):
            continue
        if linea.startswith("## "):
            secciones.append((linea[3:],[]))
        else:
            if not secciones:
                secciones.append(("",[]))
            secciones[-1][1].append(linea)
    return secciones


def elevador(c,x,y,w,h):
    c.setFillColor(color(MINT));c.roundRect(x,y,w,h,7,fill=1,stroke=0)
    left=x+w*.22
    escala=h*.70/15
    for i in range(6):
        yi=y+h*.12+i*3*escala
        c.setStrokeColor(color("#B1C6BF"));c.line(left-18,yi,x+w*.67,yi)
        texto(c,left-43,yi-3,f"P{i}",9,tinta=GRIS)
    c.setStrokeColor(color(VERDE))
    for k in (0,38):
        c.line(left+k,y+h*.1,left+k,y+h*.85)
    c.setFillColor(color(VERDE));c.rect(left+2,y+h*.48,34,h*.14,fill=1,stroke=0)
    c.setStrokeColor(color(PAPEL));c.line(left+19,y+h*.48,left+19,y+h*.62)
    c.setFillColor(color(COBRE));c.roundRect(left+7,y+h*.87,26,10,3,fill=1,stroke=0)
    texto(c,x+w*.60,y+h*.87,"Motor de tracción",11)
    texto(c,x+w*.60,y+h*.53,"Cabina y puerta",11)
    texto(c,x+w*.60,y+h*.18,"Recorrido de 15 m",11)


def grafica(c,x,y,w,h,series,etiqueta,unidad,limites=None,corte=None):
    """Ejes en coordenadas lineales y leyenda en la figura."""
    colores=[VERDE,COBRE,"#7586A9"]
    largo=max(len(a) for _,a in series)
    vals=[v for _,a in series for v in a if v is not None]
    lo,hi=limites or (min(vals),max(vals))
    if hi==lo: hi+=1
    lx=x+40; ly=y+24; gx=w-56; gy=h-61
    def xx(i): return lx+i*gx/max(largo-1,1)
    def yy(v): return ly+(v-lo)*gy/(hi-lo)
    for j in range(5):
        val=lo+(hi-lo)*j/4
        c.setStrokeColor(color("#D1DFDA"));c.line(lx,yy(val),lx+gx,yy(val))
        texto(c,x,yy(val)-3,f"{val:.1f}",8,tinta=GRIS)
    for i,(name,arr) in enumerate(series):
        c.setStrokeColor(color(colores[i]));c.setLineWidth(1.3);p=c.beginPath();iniciado=False
        for n,v in enumerate(arr):
            if v is None:
                iniciado=False
            elif not iniciado:
                p.moveTo(xx(n),yy(v));iniciado=True
            else:
                p.lineTo(xx(n),yy(v))
        c.drawPath(p)
        texto(c,lx+i*132,y+h-14,name,9,"Helvetica-Bold",colores[i])
    if corte is not None:
        c.setStrokeColor(color(GRIS));c.setDash(3,2);c.line(xx(corte),ly,xx(corte),ly+gy);c.setDash()
    texto(c,lx,y+5,"0",8,tinta=GRIS)
    texto(c,lx+gx-20,y+5,str(largo-1),8,tinta=GRIS)
    texto(c,lx+gx*.44,y+5,etiqueta,9,tinta=GRIS)
    texto(c,x,y+h-14,unidad,8,tinta=GRIS)


def flujo(c,x,y,w,h,etapas):
    alto=h/len(etapas)
    for i,(a,b) in enumerate(etapas):
        yy=y+h-(i+1)*alto
        c.setFillColor(color(MINT if i%2==0 else "#F2F5EF"));c.rect(x,yy,w,alto-2,fill=1,stroke=0)
        texto(c,x+10,yy+alto*.38,a,10,"Helvetica-Bold",VERDE)
        texto(c,x+w*.34,yy+alto*.38,b,10)


def figura(c,tipo,x,y,w,h):
    if tipo=="activo": elevador(c,x,y,w,h)
    elif tipo=="panel":
        c.drawImage(str(ROOT/"evidencia/panel_operativo.png"),x,y,w,h,preserveAspectRatio=True,anchor="c")
    elif tipo=="viaje":
        valores=[15*(1-math.cos(math.pi*min(t/20,1)))/2 for t in range(60)]
        grafica(c,x,y,w,h,[("Ascenso",valores),("Descenso",[15-v for v in valores])],"segundo","m",(0,15))
    elif tipo=="temperatura":
        datos=[d["motor.temperatura"][0] for _,d in generar(900)["muestras"] if "motor.temperatura" in d]
        grafica(c,x,y,w,h,[("Temperatura simulada",datos)],"muestra de 5 s","°C",(38,46))
    elif tipo=="puerta":
        v=serie_real()
        grafica(c,x,y,w,h,[("Observado",v),("AR(1)",[None]+[P["intercepto"]+P["pendiente"]*a for a in v[:-1]])],
                "minuto relativo","dB",(0,105),P["corte"])
    elif tipo=="ov":
        # Dos recorridos: datos hacia el mantenedor y expediente de retorno.
        pasos=[("Activo simulado","Cinco captadores"),("Pasarela","Lote UTC y acuse"),("Borde","Calidad y riesgo"),
               ("Archivo de órdenes","Cierre y hallazgo"),("Técnico","Revisión en campo"),("Responsable","Programa la visita")]
        ancho=w/3-14
        for i,(nombre,subtitulo) in enumerate(pasos):
            col=i%3
            xx=x+col*w/3
            yy=y+(h*.61 if i<3 else h*.15)
            c.setFillColor(color(MINT));c.roundRect(xx,yy,ancho,38,4,fill=1,stroke=0)
            texto(c,xx+7,yy+22,nombre,10,"Helvetica-Bold",VERDE)
            texto(c,xx+7,yy+8,subtitulo,8,tinta=GRIS)
            if col<2:
                cx=xx+ancho+6; cy=yy+19
                sentido=1 if i<3 else -1
                c.setStrokeColor(color(VERDE));c.line(cx-6,cy,cx+6,cy)
                for dy in (-3,3):c.line(cx+5*sentido,cy,cx+sentido,cy+dy)
        cx=x+w*5/6-7; arriba=y+h*.61; abajo=y+h*.15+39
        c.line(cx,arriba,cx,abajo)
        for dx in (-3,3):c.line(cx,abajo,cx+dx,abajo+4)
    elif tipo=="orden":
        flujo(c,x,y,w,h,[("1. Evidencia","Seleccionar una ventana con diagnóstico."),("2. Planificación","Registrar motivo y visita prevista en UTC."),("3. Inspección","Contrastar el estado en la intervención."),("4. Cierre","Incorporar hallazgo y fecha al expediente.")])
    elif tipo=="corte":
        flujo(c,x,y,w,h,[("Calidad individual","Separar ausencia, adquisición y fuera de rango."),("Cobertura","Exigir al menos el 95 % en cada canal."),("Coherencia","Suspender si el contador retrocede."),("Salida","Permitir escenarios solo con datos suficientes.")])
    elif tipo=="validacion":
        flujo(c,x,y,w,h,[("4 Hz","240 observaciones por minuto."),("326 minutos iniciales","325 parejas para ajustar dos coeficientes."),("140 minutos finales","139 predicciones en el tramo reservado."),("Comparador","Persistencia a un paso con los mismos pares.")])
    elif tipo=="datos":
        flujo(c,x,y,w,h,[("Identidad","Activo, versión e inicio de ventana."),("Transacción","Reserva de escritura y comprobación de huella."),("Crudo","JSON canónico y momento de recepción."),("Estado","Resumen y diagnóstico confirmados juntos.")])
    elif tipo=="capas":
        flujo(c,x,y,w,h,[("Activo","Cabina, puerta, motor e instrumentos virtuales."),("Pasarela","HTTP con acuse por ventana."),("Archivo","SQLite con crudo y resultados."),("Modelo","Agregación, clasificación y escenarios."),("Servicios","API de mantenimiento y campaña de puerta."),("Puesto","Panel y registro de decisiones.")])
    else: raise ValueError(tipo)


def bloques(c,ls,y,ancho,x=45):
    i=0
    while i<len(ls):
        l=ls[i].strip();i+=1
        if not l:continue
        if l.startswith("|"):
            filas=[]
            while True:
                if not re.match(r"^\|[-:| ]+\|$",l):filas.append([a.strip() for a in l.strip("|").split("|")])
                if i>=len(ls) or not ls[i].strip().startswith("|"):break
                l=ls[i].strip();i+=1
            y=tabla(c,x,y,filas,ancho)
        elif l.startswith("```"):
            tipo=l[3:];codigo=[]
            while i<len(ls) and not ls[i].startswith("```"):
                codigo.append(ls[i]);i+=1
            i+=1
            if tipo=="mermaid":
                figura(c,"ov",x,y-145,ancho,145);y-=152
            else:
                for s in codigo:
                    y=par(c,x+6,y,s,ancho-12,9.3,13,"Courier",VERDE)
        else:
            caption=l.startswith(("Tabla ","Figura "))
            y=par(c,x,y,l,ancho,9 if caption else 11,13 if caption else 16,"Helvetica-Oblique" if caption else "Helvetica",GRIS if caption else TINTA)
    return y


def portada(c,titulo,sub):
    c.setFillColor(color(VERDE));c.rect(0,0,W,H,fill=1,stroke=0)
    texto(c,48,H-70,"UNIVERSIDAD INTERCONTINENTAL DE LA EMPRESA",11,"Helvetica-Bold","#DEEEE6")
    y=H-168
    for t in titulo:
        texto(c,48,y,t,40,"Helvetica-Bold","#FFFFFF");y-=48
    par(c,48,y-12,sub,W-100,16,23,"Helvetica","#D2E5DA")
    elevador(c,48,140,W-96,260)
    texto(c,48,96,"Yago Búa   /   Asignatura de Gemelos Digitales",13,"Helvetica","#FFFFFF")
    texto(c,48,71,"Diciembre de 2026",11,"Helvetica","#CFDFD9")
    c.showPage()


def memoria():
    c=Canvas(str(OUT/"Memoria_tecnica_ASC01.pdf"),pagesize=A4)
    c.setTitle("ASC-01 · Memoria técnica del gemelo digital")
    portada(c,["Gemelo digital de un","ascensor residencial"],"Memoria de diseño, construcción y validación del servicio de mantenimiento predictivo.")
    pages=[]
    def add(grupo,nom,*partes,fig=None,pie=None):
        pages.append((grupo,nom,partes,fig,pie))
    def sec(doc,i):
        return leer(doc)[i][1]
    add("CONOPS","La decisión de mantenimiento",sec("conops",0),sec("conops",1),fig="activo",pie="Figura 2. Alzado conceptual del activo virtual. Fuente: geometría de diseño ASC-01.")
    add("CONOPS","Actores y flujo de información",sec("conops",2),sec("conops",3))
    add("CONOPS","Operación durante un turno",sec("conops",4),sec("contratos_operativos",4),fig="orden",pie="Figura 3. Ciclo de una intervención en el servicio de mantenimiento.")
    add("CONOPS","Inventario y contexto del edificio",sec("implantacion",1),sec("conops",7))
    add("CONOPS","Objetivos y coste de una visita",sec("conops",5),sec("implantacion",4))
    add("CONOPS","Madurez y aceptación externa",sec("conops",6),sec("implantacion",2),sec("verificacion",3))
    add("CONOPS","Servicios y criterio de aceptación",sec("implantacion",0))
    req=leer("requisitos")[0][1]
    filas=[a for a in req if a.startswith("|")]
    for i in range(3):
        add("Requisitos",f"Obligaciones {i*8+1:02d} a {i*8+8:02d}",[req[1]] if len(req)>1 else [],filas[:2]+filas[2+i*8:2+(i+1)*8],
            ["El caso identifica la prueba en la matriz. Consulte la evidencia de campo antes de dar por satisfechos los requisitos de explotación."])
    for i,(title,fig,more) in enumerate([
        ("Frontera y configuración","activo",[]),("Referencias y control de cambios",None,sec("implantacion",5)),
        ("Decisiones y alternativas",None,[]),("Arquitectura física y lógica","capas",[]),
        ("Ejecución, acuses y recuperación","datos",[]),("Contratos internos y externos",None,sec("contratos_operativos",2)),
        ("Trazabilidad y dimensionado",None,sec("laboratorio",2)),("Modos de fallo y recuperación","corte",[]) ]):
        add("Diseño",title,sec("diseno",i),more,fig=fig,pie="Esquema de diseño del laboratorio ASC-01. Fuente: implementación versionada.")
    add("Diseño","Configuración hardware y software",sec("inventario",0))
    add("Diseño","Decisiones y trazabilidad inversa",sec("asignacion",0))
    add("Diseño","Modos de fallo y respuesta",sec("fallos",0))
    add("IF-01 · Pasarela","Estructura de la captura",sec("interfaces",0))
    add("IF-01 · Pasarela","Alta y reloj de adquisición",sec("contratos_operativos",0),fig="viaje",pie="Figura 4. Recorrido de referencia durante un minuto simulado. Fuente: activo.py.")
    add("IF-01 · Pasarela","Catálogo y reglas de calidad",sec("interfaces",1))
    add("IF-01 · Pasarela","Validación del mensaje",sec("contratos_operativos",1),sec("laboratorio",1))
    add("IF-01 · Pasarela","Evidencia de un lote nominal",sec("laboratorio",0),fig="temperatura",pie="Figura 5. Las 180 lecturas térmicas del lote de inicio 900. Fuente: simulador ASC-01.")
    tags=leer("fichas_tags")
    for start,fin in [(0,3),(3,5)]:
        detalle=[]
        for nombre,lineas in tags[start:fin]:
            detalle.extend([nombre,*lineas])
        add("IF-01 · Pasarela","Fichas de tracción" if start==0 else "Fichas de cabina y puerta",detalle)
    add("IF-02 · Mantenimiento","Consulta del estado y suscripción",sec("interfaces",2),fig="panel",pie="Figura 9. Panel servido por HTTP y renderizado en Chromium. Captura completa en evidencia/panel_operativo.png.")
    add("IF-02 · Mantenimiento","Contrato de escritura",sec("interfaces",3),fig="orden",pie="La fecha prevista se expresa en el reloj UTC lógico del activo.")
    add("IF-02 · Mantenimiento","Transiciones de la orden",sec("contratos_operativos",3),sec("contratos_operativos",5))
    add("IF-02 · Mantenimiento","Recuperación histórica",sec("laboratorio",5),sec("interfaces",5))
    add("IF-02 · Mantenimiento","Diagnóstico del enlace",sec("laboratorio",6),fig="corte",pie="La pérdida de datos de un instrumento y el silencio de la pasarela tienen indicadores distintos.")
    add("IF-03 · Campaña","Contrato de la fuente física",sec("contratos_operativos",6),sec("interfaces",4))
    add("IF-03 · Campaña","Reducción y calidad del CSV",sec("contratos_operativos",7),fig="validacion",pie="Figura 6. Partición cronológica. Fuente: campaña pública y puerta.py.")
    add("IF-03 · Campaña","Consulta y alineación temporal",sec("contratos_operativos",8),fig="puerta",pie="Figura 7. Observación y predicción en dB. Línea discontinua: comienzo de prueba. Fuente: Axenie y Bortoli (2020).")
    add("IF-03 · Campaña","Cambios bruscos y límites",sec("laboratorio",4),[ "|Minuto|Anterior (dB)|Observado (dB)|Predicho (dB)|Error (dB)|","|---|---|---|---|---|",*["|"+"|".join([str(r["minuto"])]+[f"{r[k]:.3f}" for k in ("anterior","observado","estimado","error")])+"|" for r in E["puerta"]["mayores_errores"]],"Tabla 18. Mayores residuos absolutos del tramo reservado. Fuente: ensayos.py."])
    add("IF-03 · Campaña","Sustitución y aceptación de campaña",sec("implantacion",3),sec("laboratorio",7))
    add("Maqueta","Jerarquía y configuración construida",sec("maqueta",0))
    add("Maqueta","Vínculo con el servicio",sec("maqueta",1),sec("maqueta",2),fig="activo",pie="Figura 8. Correspondencia funcional entre la geometría y los componentes de la interfaz.")
    add("Modelos","MOD-001 · Cinemática de cabina",sec("modelos",0),fig="viaje",pie="Referencia de diseño. Se deben calibrar cotas y tiempos con el ascensor instalado.")
    add("Modelos","MOD-002 · Diagnóstico de tracción",sec("modelos",1))
    add("Modelos","MOD-002 · Sensibilidad de decisiones",sec("laboratorio",3),sec("modelos",3))
    add("Modelos","MOD-003 · Predicción de puerta",sec("modelos",2))
    add("Operación","Arranque, parada y acceso",sec("operacion",0),sec("operacion",1))
    add("Operación","Recuperación y diagnóstico",sec("operacion",2),sec("operacion",4))
    add("Operación","Perfil piloto y acceso cifrado",sec("piloto",0))
    add("Verificación","Configuración y aceptación",sec("verificacion",0),sec("implantacion",0))
    matriz=sec("verificacion",1)
    for i in range(2):
        add("Verificación",f"Resultados de requisitos {i*12+1:02d} a {i*12+12:02d}",matriz[:2]+matriz[2+i*12:2+(i+1)*12],[matriz[-1]])
    add("Verificación","Aceptación física y trimestral",sec("verificacion",2),sec("modelos",4))
    add("Verificación","Resultados y decisión de mantenimiento",sec("verificacion",4))
    add("Sostenimiento","Responsables y periodicidades",sec("operacion",3))
    add("Sostenimiento","Bajas, incidencias y cambios",sec("piloto",1))
    add("Referencias","Bibliografía y reproducción",[
        "Búa, Y. (2026). Borrador de un Gemelo Digital: Ascensor. Unidad I, sesión 01. Documento de necesidades del proyecto.",
        "Universidad Intercontinental de la Empresa. Guía para la construcción de un gemelo digital. Capítulos 4 y 7 y anexos 10.1 a 10.4.",
        "Universidad Intercontinental de la Empresa. Rúbrica de evaluación del proyecto de gemelo digital. Criterios A1 a B5.",
        "Axenie, C. y Bortoli, S. (2020). Predictive maintenance dataset. Huawei Munich Research Center. Zenodo. DOI 10.5281/zenodo.3653909.",
        "Khronos Group. glTF 2.0 Specification. Formato de intercambio de la maqueta. https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html",
        "Repositorio y versiones del software: github.com/yagobl/Gemelo_Digital_Proyecto. La carpeta evidencia conserva datos reducidos y resultados legibles por máquina.",
        "Repetir python puerta.py para contrastar la campaña histórica, python diagnostico.py para evaluar el clasificador y python ensayos.py para reconstruir el análisis de sensibilidad. Para la prueba operativa, ejecutar comprobar_despliegue.py y conservar el número de revisión de la sesión."])
    # Índice enlazado y marcadores por capítulo.
    texto(c,45,H-76,"Índice de la memoria",30,"Helvetica-Bold",VERDE)
    y=H-120
    prev=None
    for i,(grupo,title,_,_,_) in enumerate(pages):
        if grupo!=prev:
            texto(c,49,y,grupo,13);texto(c,W-70,y,str(i+3),13,"Helvetica-Bold",VERDE)
            c.linkRect("",f"p{i}",(45,y-5,W-45,y+15),relative=0,thickness=0)
            y-=35
        prev=grupo
    c.showPage()
    prev=None
    for i,(grupo,title,partes,fig,pie) in enumerate(pages):
        c.bookmarkPage(f"p{i}")
        if grupo!=prev:c.addOutlineEntry(grupo,f"p{i}",0)
        prev=grupo
        c.setFillColor(color(VERDE));c.rect(0,H-11,W,11,fill=1,stroke=0)
        texto(c,45,H-51,grupo.upper(),10,"Helvetica-Bold",VERDE)
        y=par(c,45,H-75,title,W-90,26,30,"Helvetica-Bold",TINTA)-10
        for ls in partes:y=bloques(c,ls,y,W-90)
        if fig:
            h=min(330 if fig=="panel" else 185,y-106)
            if h>80:
                figura(c,fig,45,y-h,W-90,h);y-=h+8
                if pie:y=par(c,45,y,pie,W-90,9,13,"Helvetica-Oblique",GRIS)
        if y<40:raise RuntimeError(f"Desbordamiento {title}: {y}")
        c.setStrokeColor(color("#C4D2CC"));c.line(45,42,W-45,42)
        texto(c,45,27,"ASC-01   /   Memoria técnica",9,tinta=GRIS)
        texto(c,W-80,27,f"{i+3} / {len(pages)+2}",9,tinta=GRIS)
        c.showPage()
    c.save()
    from expediente import fichas, separar
    fichas()
    separar(pages)


if __name__=="__main__":
    memoria()
