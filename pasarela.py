"""Productor de telemetría con retransmisión del mismo lote tras un fallo de red."""
import argparse
import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from activo import generar


def ejecutar(url, token, periodo, inicio):
    if inicio is None:
        while True:
            try:
                with urlopen(url + "/api/estado", timeout=10) as r:
                    ventanas = json.load(r)["ventanas"]
                inicio = ventanas[0]["inicio"] + 900 if ventanas else int(time.time()) // 900 * 900
                break
            except (URLError, TimeoutError):
                time.sleep(2)
    indice = 0
    while True:
        modo = ("normal", "desgaste", "corte", "normal")[indice % 4]
        lote = generar(inicio + indice * 900, modo)
        req = Request(url + "/api/lotes", data=json.dumps(lote).encode(),
                      headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
        try:
            with urlopen(req, timeout=10) as respuesta:
                print(lote["inicio"], modo, respuesta.status, flush=True)
        except HTTPError as exc:
            if exc.code < 500:
                raise SystemExit(f"Lote rechazado: HTTP {exc.code}") from exc
            time.sleep(2)
            continue
        except (URLError, TimeoutError):
            time.sleep(2)
            continue
        indice += 1
        time.sleep(periodo)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--url", default="http://127.0.0.1:8080")
    p.add_argument("--periodo", type=float, default=8)
    p.add_argument("--inicio", type=int)
    args = p.parse_args()
    inicio = args.inicio
    ejecutar(args.url.rstrip("/"), os.environ.get("ASC_INGESTA", "laboratorio-ingesta"), args.periodo, inicio)
