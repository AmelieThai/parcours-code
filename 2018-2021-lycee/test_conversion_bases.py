import unittest
from conversion_bases import convertir

class BasesTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(convertir(255, 16), 'FF')
        self.assertEqual(convertir(42, 2), '101010')
        self.assertEqual(convertir(35, 36), 'Z')
    def test_zero_et_aller_retour(self):
        self.assertEqual(convertir(0, 2), '0')
        for base in range(2, 37):
            for n in (1, 10, 127, 65535): self.assertEqual(int(convertir(n, base), base), n)
    def test_erreurs(self):
        for args in ((-1, 2), (1, 1), (1, 37), (True, 2), (2, 2.5)):
            with self.assertRaises(ValueError): convertir(*args)

if __name__ == '__main__': unittest.main()
