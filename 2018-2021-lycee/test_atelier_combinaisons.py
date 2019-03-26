import unittest
from atelier_combinaisons import factorielle


class AtelierTests(unittest.TestCase):
    def test_factorielle_reference(self):
        self.assertEqual(factorielle(5),120); self.assertEqual(factorielle(0),1)
    def test_factorielle_erreurs(self):
        for n in (-1,True,2.5):
            with self.assertRaises(ValueError): factorielle(n)

if __name__ == "__main__": unittest.main()
