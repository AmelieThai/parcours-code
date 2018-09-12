import unittest
from atelier_unite_longueur import en_metres


class AtelierTests(unittest.TestCase):
    def test_metres_reference(self):
        self.assertEqual(en_metres(250, 'cm'), 2.5)
        self.assertEqual(en_metres(3, 'km'), 3000)
    def test_metres_contrats(self):
        self.assertEqual(en_metres(0, 'mm'), 0)
        for args in [(-1,'m'), (1,'pied'), (float('nan'),'m')]:
            with self.assertRaises(ValueError): en_metres(*args)

if __name__ == "__main__": unittest.main()
