import unittest
from atelier_unite_longueur import en_metres
from atelier_unite_longueur import convertir

class AtelierTests(unittest.TestCase):
    def test_metres_reference(self):
        self.assertEqual(en_metres(250, 'cm'), 2.5)
        self.assertEqual(en_metres(3, 'km'), 3000)
    def test_metres_contrats(self):
        self.assertEqual(en_metres(0, 'mm'), 0)
        for args in [(-1,'m'), (1,'pied'), (float('nan'),'m')]:
            with self.assertRaises(ValueError): en_metres(*args)

    def test_conversion_reference(self):
        self.assertEqual(convertir(2, 'km', 'cm'), 200000)
        self.assertAlmostEqual(convertir(123, 'mm', 'cm'), 12.3)
    def test_conversion_aller_retour_et_erreur(self):
        for source in ('mm','cm','m','km'):
            self.assertAlmostEqual(convertir(convertir(12,source,'m'),'m',source),12)
        with self.assertRaises(ValueError): convertir(1,'m','inconnue')

if __name__ == "__main__": unittest.main()
