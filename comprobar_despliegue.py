"""Prueba de aceptación contra procesos independientes ya arrancados."""
import json
import time
from urllib.request import urlopen


def comprobar(url="http://127.0.0.1:8080"):
    limite = time.monotonic() + 90
    while time.monotonic() < limite:
        with urlopen(url+"/api/estado",timeout=5) as r:
            ventanas = list(reversed(json.load(r)["ventanas"]))
        for i in range(len(ventanas)-3):
            a,b,c,d=ventanas[i:i+4]
            if (a["escenarios"].get("base",{}).get("prioridad")=="rutina" and
                b["escenarios"].get("base",{}).get("prioridad")=="urgente" and
                c["estado"]=="sin datos fiables" and d["estado"]=="válido"):
                print("Conforme: normal, desgaste, desconexión y recuperación", [v["inicio"] for v in (a,b,c,d)])
                return
        time.sleep(1)
    raise RuntimeError("No se observó el ciclo de cuatro ventanas")


if __name__=="__main__":
    comprobar()
