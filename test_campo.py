import unittest
from campo import trimestre


class Indicadores(unittest.TestCase):
    def test_denominador(self):
        self.assertIsNone(trimestre(0,100,2,100,0,0)["objetivos"])

    def test_limites(self):
        self.assertTrue(trimestre(10,1000,8,1000,9,100)["objetivos"])
        self.assertFalse(trimestre(10,1000,8,1000,10,100)["objetivos"])
