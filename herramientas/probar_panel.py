"""Ensayo del navegador real en una base desechable y una instancia aislada."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
from urllib.request import Request, urlopen
import json

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from activo import generar
from servidor import servicio


def comprobar(captura=None):
    candidatos=[os.getenv("CHROME"),shutil.which("google-chrome"),shutil.which("chromium"),
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
    navegador=next((str(p) for p in candidatos if p and Path(p).is_file()),None)
    if not navegador:
        raise RuntimeError("Indique una ruta a Chromium o Chrome en CHROME")
    with tempfile.TemporaryDirectory() as temp:
        with servicio("127.0.0.1",0,Path(temp)/"prueba.sqlite",8,"iot","operador") as http:
            th=threading.Thread(target=http.serve_forever)
            th.start()
            try:
                base="http://127.0.0.1:"+str(http.server_port)
                for i,modo in enumerate(["normal","desgaste"]):
                    lote=generar(1796256000+i*900,modo)
                    req=Request(base+"/api/lotes",json.dumps(lote).encode(),headers={"Authorization":"Bearer iot"})
                    with urlopen(req,timeout=10) as r:
                        assert r.status==201
                opciones=[navegador,"--headless","--disable-gpu","--no-sandbox","--disable-dev-shm-usage",
                          "--hide-scrollbars","--no-first-run","--user-data-dir="+str(Path(temp)/"chrome"),
                          "--window-size=1280,1450","--virtual-time-budget=5000","--dump-dom"]
                if captura:
                    opciones.append("--screenshot="+str(Path(captura).resolve()))
                r=subprocess.run([*opciones,base],capture_output=True,timeout=60)
                dom=r.stdout.decode("utf-8",errors="replace")
                for marca in (">URGENTE<","lecturas comunicadas correctamente","139 predicciones reservadas","Descargar captura CSV"):
                    if marca not in dom:
                        raise AssertionError("Falta en el DOM: "+marca)
                if captura and not Path(captura).is_file():
                    raise RuntimeError("Chrome no guardó la captura")
                print("Conforme: diagnóstico, datos crudos, exportación y referencia histórica en Chromium.")
            finally:
                http.shutdown()
                th.join()


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--captura")
    comprobar(p.parse_args().captura)
