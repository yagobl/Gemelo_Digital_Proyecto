import csv
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

from activo import CANALES
from campana import recuentos
from campo import comparar


class Campana(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.dir = Path(temporal.name)

    def archivo(self, nombre, filas):
        ruta = self.dir / nombre
        with ruta.open("w", newline="", encoding="utf-8") as salida:
            csv.writer(salida).writerows(filas)
        return ruta

    def test_hueco_comun_y_limite(self):
        muestras = [(t, tag, 2) for tag, cfg in CANALES.items()
                    for t in range(0, 10, cfg[3]) if t != 5]
        med = self.archivo("med.csv", [("utc","tag","valor"), *[(t,k,2.1) for t,k,_ in muestras]])
        ref = self.archivo("ref.csv", [("utc","tag","valor"), *muestras])
        for r in comparar(med,ref,0,10):
            self.assertEqual(r["sin_pareja"],0)
            self.assertEqual(r["ausentes_en_ambos"],1)
            self.assertEqual(r["fuera_tolerancia"],0)
        with self.assertRaises(ValueError):
            comparar(med,ref,1,10)

    def test_registros_trimestrales(self):
        dia = date(2024,1,1)
        dias = []
        while dia < date(2024,7,1):
            dias.append((dia.isoformat(),10))
            dia += timedelta(days=1)
        jornadas = self.archivo("j.csv",[("fecha","ciclos"),*dias])
        filas = [("id","fecha","tipo"),("A1","2024-02-29","averia_imprevista"),
                 ("P1","2024-04-01","alerta_confirmada"),("P2","2024-06-30","alerta_pendiente")]
        partes = self.archivo("p.csv",filas)
        def contar():
            return recuentos(jornadas,partes,"2024-01-01","2024-04-01")
        base,piloto = contar()
        self.assertEqual((base["ciclos"],base["averias"]),(910,1))
        self.assertEqual((piloto["confirmadas"],piloto["pendientes"]),(1,1))
        self.archivo("p.csv",[*filas,filas[-1]])
        with self.assertRaisesRegex(ValueError,"duplicado"):
            contar()
        self.archivo("p.csv",filas)
        self.archivo("j.csv",[("fecha","ciclos"),*dias[:-1]])
        with self.assertRaisesRegex(ValueError,"2024-06-30"):
            contar()
