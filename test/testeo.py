import unittest
from src.suma import sumar

class TestSuma(unittest.TestCase):
    
    def test_suma_enteros(self):
        self.assertEqual(sumar(2, 3), 5)
    
    def test_suma_negativos(self):
        self.assertEqual(sumar(-2, -3), -5)
    
    def test_suma_mixto(self):
        self.assertEqual(sumar(-2, 3), 1)

if __name__ == '__main__':
    unittest.main()