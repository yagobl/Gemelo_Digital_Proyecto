"""Construye una escena glTF con malla cúbica compartida y metadatos de ingeniería."""
import base64
import json
from pathlib import Path
import struct
from activo import CANALES

puntos = [(x,y,z) for z in (-0.5,0.5) for y in (-0.5,0.5) for x in (-0.5,0.5)]
indices = [0,2,1,1,2,3,4,5,6,5,7,6,0,1,4,1,5,4,2,6,3,3,6,7,0,4,2,2,4,6,1,3,5,3,7,5]
raw = b"".join(struct.pack("<fff",*p) for p in puntos)+bytes(indices)


def pieza(nombre, xyz, escala, serie):
    return {"name": nombre, "mesh": 0, "translation": xyz, "scale": escala,
            "extras": {"serie": serie, "revision": "LAB-1", "tags":[k for k,v in CANALES.items() if v[-1]==nombre]}}


def escena():
    nodos = [{"name":"ASC-01","children":[1,2,3,4]},
             pieza("guia",[-1.3,8.5,0],[0.12,17,0.12],"SIM-G01"),
             pieza("motor",[0,18,0],[1.2,0.8,0.8],"SIM-M01"),
             {"name":"conjunto_movil","children":[5,6]},
             pieza("guia_derecha",[1.3,8.5,0],[0.12,17,0.12],"SIM-G02"),
             pieza("cabina",[0,1.05,0],[1.8,2.1,1.4],"SIM-C01"),
             pieza("puerta",[0,1.05,0.73],[1.45,1.85,0.06],"SIM-P01")]
    return {"asset":{"version":"2.0","generator":"ASC-01"},"scene":0,"scenes":[{"nodes":[0]}],
            "nodes":nodos,"meshes":[{"primitives":[{"attributes":{"POSITION":0},"indices":1}]}],
            "buffers":[{"byteLength":len(raw),"uri":"data:application/octet-stream;base64,"+base64.b64encode(raw).decode()}],
            "bufferViews":[{"buffer":0,"byteOffset":0,"byteLength":96,"target":34962},
                           {"buffer":0,"byteOffset":96,"byteLength":36,"target":34963}],
            "accessors":[{"bufferView":0,"componentType":5126,"count":8,"type":"VEC3","min":[-0.5]*3,"max":[0.5]*3},
                         {"bufferView":1,"componentType":5121,"count":36,"type":"SCALAR"}]}


if __name__ == "__main__":
    Path(__file__).with_name("maqueta.gltf").write_text(json.dumps(escena(),indent=2))
