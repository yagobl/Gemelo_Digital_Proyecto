import json
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from activo import CANALES, generar, validar
from archivo import Conflicto, conexion, copiar, estado, ingerir, iniciar, registrar
from diagnostico import evaluar, resumir
from maqueta import escena
from puerta import RESULTADO, evaluar as evaluar_puerta, serie_real
from servidor import servicio


class Laboratorio(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.ruta = Path(temp.name)/"asc.sqlite"
        iniciar(self.ruta)
        self.lote = generar(900)

    def test_cadencias(self):
        for k, cfg in CANALES.items():
            self.assertEqual(sum(k in d for _, d in self.lote["muestras"]), 900//cfg[3])
        self.assertEqual(set(resumir(self.lote)["cobertura"].values()), {1})

    def test_recorrido(self):
        p = [d["cabina.posicion"][0] for _,d in self.lote["muestras"] if "cabina.posicion" in d]
        self.assertEqual((min(p),max(p)), (0,15))
        # Puntos calculados a 0, 5, 10, 15 y 20 s en un viaje de 15 m.
        ascenso = [0,2.1966991411,7.5,12.8033008589,15] + [15]*7
        referencia = []
        for viaje in range(15,30):
            referencia.extend([15-v if viaje%2 else v for v in ascenso])
        self.assertEqual(len(p),len(referencia))
        self.assertLessEqual(max(abs(v-r) for v,r in zip(p,referencia)),0.0005)

    def test_contrato(self):
        for dato in [dict(self.lote,inicio=1),dict(self.lote,activo="ASC-02"),
                     dict(self.lote,muestras=[[0,{}],[0,{}]]),dict(self.lote,muestras=[[0,{"motor.corriente":[float("nan"),0,0]}]])]:
            with self.assertRaises(ValueError):
                validar(dato)

    def test_persistencia(self):
        ingerir(self.ruta,self.lote)
        with conexion(self.ruta) as db:
            row=db.execute("SELECT crudo,informe FROM lotes").fetchone()
        self.assertEqual(json.loads(row[0]),self.lote)
        self.assertEqual(json.loads(row[1]),resumir(self.lote))

    def test_reintento(self):
        self.assertTrue(ingerir(self.ruta,self.lote))
        self.assertFalse(ingerir(self.ruta,self.lote))
        self.assertEqual(len(estado(self.ruta,8)["ventanas"]),1)

    def test_conflicto(self):
        ingerir(self.ruta,self.lote)
        with self.assertRaises(Conflicto):
            ingerir(self.ruta,generar(900,"corte"))

    def test_calidad(self):
        self.lote["muestras"][0][1]["motor.vibracion"]=[50,0,0]
        self.lote["muestras"][1][1]["motor.vibracion"]=[2,1,0]
        self.assertAlmostEqual(resumir(self.lote)["cobertura"]["motor.vibracion"],898/900)

    def test_compatibilidad_v1(self):
        antiguo = generar(900)
        antiguo["version"] = 1
        for _, muestra in antiguo["muestras"]:
            for tag, (v,q,k) in muestra.items():
                muestra[tag] = [v,1-q]
        validar(antiguo)
        self.assertEqual(resumir(antiguo),resumir(self.lote))
        ingerir(self.ruta,antiguo)
        self.assertFalse(ingerir(self.ruta,antiguo))

    def test_codigo_sensor(self):
        self.lote["muestras"][0][1]["motor.corriente"]=[11,0,10]
        self.assertEqual(resumir(self.lote)["calidad"]["motor.corriente"]["fallo_sensor"],1)
        self.lote["muestras"][0][1]["motor.corriente"][2]=99
        with self.assertRaises(ValueError):
            validar(self.lote)

    def test_reinicio_contador(self):
        self.lote["muestras"][20][1]["puerta.ciclos"] = [0,0,0]
        resumen = resumir(self.lote)
        self.assertEqual(resumen["estado"], "contador reiniciado")
        self.assertFalse(resumen["escenarios"])

    def test_corte(self):
        self.assertFalse(resumir(generar(900,"corte"))["escenarios"])
        self.lote["muestras"]=self.lote["muestras"][46:]
        self.assertFalse(resumir(self.lote)["escenarios"])

    def test_reloj(self):
        ingerir(self.ruta,self.lote)
        t=estado(self.ruta,8)["recibido"]
        self.assertEqual(estado(self.ruta,8,t+16)["enlace"],"sin enlace")
        self.assertEqual(estado(self.ruta,8,t+15)["enlace"],"en línea")

    def test_riesgo(self):
        m=evaluar()
        self.assertLess(m["brier"],m["brier_constante"])
        self.assertEqual(m["tp"]+m["tn"]+m["fp"]+m["fn"],2000)

    def test_plazos(self):
        for modo,horas in [("normal",168),("desgaste",4)]:
            s=resumir(generar(900,modo))["escenarios"]["base"]
            self.assertTrue(0<=s["riesgo"]<=1)
            self.assertEqual(s["horas"],horas)

    def test_escenarios(self):
        s=resumir(self.lote)["escenarios"]
        for caso,variable,factor in [("vibracion","vibracion",1.15),("trafico","ciclos",1.30)]:
            esperado=s["base"]["entradas"].copy()
            esperado[variable]*=factor
            self.assertEqual(esperado,s[caso]["entradas"])

    def test_maqueta(self):
        m=json.loads(Path(__file__).with_name("maqueta.gltf").read_text())
        self.assertEqual(m,escena())
        etiquetas=[t for n in m["nodes"] for t in n.get("extras",{}).get("tags",[])]
        self.assertCountEqual(etiquetas,CANALES.keys())

    def test_roles(self):
        http=servicio("127.0.0.1",0,self.ruta,8,"gateway","tecnico")
        th=threading.Thread(target=http.serve_forever)
        th.start()
        self.addCleanup(http.server_close)
        self.addCleanup(th.join)
        self.addCleanup(http.shutdown)
        url="http://127.0.0.1:"+str(http.server_port)
        def post(path, body, clave):
            req=Request(url+path,json.dumps(body).encode(),headers={"Authorization":"Bearer "+clave})
            with urlopen(req,timeout=5) as r:
                return r.status
        self.assertEqual(post("/api/lotes",self.lote,"gateway"),201)
        with urlopen(url+"/api/telemetria?inicio=900") as r:
            self.assertEqual(json.load(r)["lote"],self.lote)
        with urlopen(url+"/api/exportar.csv?inicio=900") as r:
            lineas=r.read().decode().splitlines()
            self.assertEqual(lineas[0],"utc,tag,valor,q,k")
            self.assertEqual(len(lineas),2341)
        with self.assertRaises(HTTPError) as err:
            post("/api/ordenes",{"inicio":900,"texto":"Inspección"},"gateway")
        self.assertEqual(err.exception.code,403)
        self.assertEqual(post("/api/ordenes",{"inicio":900,"texto":"Inspección"},"tecnico"),201)
        self.assertEqual(post("/api/cierres",{"inicio":900,"texto":"Inspección completada"},"tecnico"),201)
        with urlopen(url+"/api/estado") as r:
            self.assertEqual(json.load(r)["ordenes"][0]["hallazgo"],"Inspección completada")

    def test_orden(self):
        ingerir(self.ruta,self.lote)
        registrar(self.ruta,900,"Revisar")
        with self.assertRaises(Conflicto):
            registrar(self.ruta,900,"Repetida")
        ingerir(self.ruta,generar(1800,"corte"))
        with self.assertRaises(ValueError):
            registrar(self.ruta,1800,"Sin evidencia")

    def test_programacion(self):
        ingerir(self.ruta,self.lote)
        with self.assertRaises(ValueError):
            registrar(self.ruta,900,"Revisar",prevista=1200)
        registrar(self.ruta,900,"Revisar",prevista=3600)
        orden = estado(self.ruta,8)["ordenes"][0]
        self.assertEqual(orden["prevista"],3600)
        self.assertEqual(orden["equipo"],"SIM-M01 / LAB-1")

    def test_cierre(self):
        ingerir(self.ruta,self.lote)
        registrar(self.ruta,900,"Revisar")
        with self.assertRaises(ValueError):
            registrar(self.ruta,900," ",True)
        registrar(self.ruta,900,"Rodamiento inspeccionado",True)
        self.assertIsNotNone(estado(self.ruta,8)["ordenes"][0]["cierre"])
        with self.assertRaises(Conflicto):
            registrar(self.ruta,900,"Otro",True)

    def test_puerta(self):
        serie=serie_real()
        m=evaluar_puerta(serie)
        guardado=json.loads(RESULTADO.read_text())
        for k,v in m.items():
            if isinstance(v, float):
                self.assertAlmostEqual(v, guardado[k], delta=1e-12, msg=k)
            else:
                self.assertEqual(v, guardado[k])
        self.assertEqual(m["pares_test"],len(serie)-m["corte"]-1)
        self.assertGreater(m["rmse_db"],m["mae_db"])
        self.assertGreater(m["mae_db"],m["mae_persistencia_db"])

    def test_copia(self):
        ingerir(self.ruta,self.lote)
        registrar(self.ruta,900,"Revisar")
        copia=self.ruta.with_name("backup.sqlite")
        nueva=self.ruta.with_name("restaurada.sqlite")
        copiar(self.ruta,copia)
        copiar(copia,nueva)
        self.assertEqual(estado(self.ruta,8),estado(nueva,8))
