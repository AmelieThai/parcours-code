import unittest
from atelier_combinaisons import factorielle
from atelier_combinaisons import choisir

class AtelierTests(unittest.TestCase):

    def test_factorielle_reference(self):
        self.assertEqual(factorielle(5), 120)
        self.assertEqual(factorielle(0), 1)

    def test_factorielle_erreurs(self):
        for n in (-1, True, 2.5):
            with self.assertRaises(ValueError):
                factorielle(n)

    def test_binomiaux_reference(self):
        self.assertEqual(choisir(10, 3), 120)
        for n in range(10):
            self.assertEqual(sum((choisir(n, k) for k in range(n + 1))), 2 ** n)
if __name__ == '__main__':
    unittest.main()
