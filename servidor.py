import argparse
import csv
import io
import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from activo import calidad_lectura
from archivo import Conflicto, estado, ingerir, iniciar, registrar, telemetria
from puerta import RESULTADO, serie_real

BASE = Path(__file__).resolve().parent


def servicio(host, puerto, ruta, periodo, ingesta, operador):
    iniciar(ruta)
    if not ingesta or not operador or ingesta == operador:
        raise ValueError("Los dos roles requieren claves distintas")

    class API(BaseHTTPRequestHandler):
        def enviar(self, codigo, datos, tipo="application/json"):
            cuerpo = json.dumps(datos, ensure_ascii=False).encode() if tipo == "application/json" else datos
            self.send_response(codigo)
            self.send_header("Content-Type", tipo + ("; charset=utf-8" if tipo.startswith("text/") else ""))
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self):
            path = urlsplit(self.path).path
            if path == "/api/estado":
                self.enviar(200, estado(ruta, periodo))
            elif path in ("/api/telemetria", "/api/exportar.csv"):
                try:
                    inicio = int(parse_qs(urlsplit(self.path).query)["inicio"][0])
                    registro = telemetria(ruta, inicio)
                except (KeyError, ValueError, OverflowError):
                    return self.enviar(400, {"error": "Indique inicio en segundos UTC"})
                if not registro:
                    return self.enviar(404, {"error": "Ventana desconocida"})
                if path == "/api/telemetria":
                    return self.enviar(200, registro)
                salida = io.StringIO(newline="")
                writer = csv.writer(salida)
                version = registro["lote"]["version"]
                campos = ("utc", "tag", "valor", "q")
                writer.writerow((*campos, "k") if version == 2 else campos)
                for segundo, canales in registro["lote"]["muestras"]:
                    for tag, lectura in canales.items():
                        valores = calidad_lectura(tag, lectura, version) if version == 2 else lectura
                        writer.writerow((inicio + segundo, tag, *valores))
                self.enviar(200, salida.getvalue().encode(), "text/csv")
            elif path == "/api/puerta":
                informe = json.loads(RESULTADO.read_text())
                serie = serie_real()
                self.enviar(200, {"informe": informe, "observado": serie,
                                  "predicho": [None]+[informe["intercepto"]+informe["pendiente"]*v for v in serie[:-1]]})
            elif path in ("/", "/maqueta.gltf"):
                fichero, mime = ("panel.html", "text/html") if path == "/" else ("maqueta.gltf", "model/gltf+json")
                self.enviar(200, (BASE / fichero).read_bytes(), mime)
            elif path == "/salud":
                self.enviar(200, {"activo": "ASC-01", "servicio": "disponible"})
            else:
                self.enviar(404, {"error": "Ruta desconocida"})

        def do_POST(self):
            if self.path not in ("/api/lotes", "/api/ordenes", "/api/cierres"):
                return self.enviar(404, {"error": "Ruta desconocida"})
            clave = ingesta if self.path == "/api/lotes" else operador
            if not hmac.compare_digest(self.headers.get("Authorization", "").encode(), ("Bearer "+clave).encode()):
                return self.enviar(403, {"error": "Credencial incorrecta"})
            try:
                longitud = int(self.headers.get("Content-Length", 0))
                if not 0 < longitud <= 600000:
                    return self.enviar(413, {"error": "Tamaño de cuerpo fuera de límites"})
                body = json.loads(self.rfile.read(longitud))
                if not isinstance(body, dict):
                    raise ValueError("Se requiere un objeto JSON")
                if self.path == "/api/lotes":
                    nuevo = ingerir(ruta, body)
                    self.enviar(201 if nuevo else 200, {"nuevo": nuevo})
                else:
                    registrar(ruta, body.get("inicio"), body.get("texto"), self.path == "/api/cierres", body.get("prevista"))
                    self.enviar(201, {"guardado": True})
            except Conflicto as exc:
                self.enviar(409, {"error": str(exc)})
            except (ValueError, OverflowError) as exc:
                self.enviar(400, {"error": str(exc)})

    return ThreadingHTTPServer((host, puerto), API)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--puerto", type=int, default=8080)
    p.add_argument("--db", default="var/asc.sqlite")
    p.add_argument("--periodo", type=float, default=8)
    a = p.parse_args()
    with servicio(a.host,a.puerto,a.db,a.periodo,os.getenv("ASC_INGESTA","laboratorio-ingesta"),
                  os.getenv("ASC_OPERADOR","laboratorio-operador")) as http:
        http.serve_forever()
