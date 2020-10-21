import random
import unittest
from echantillonnage_aleatoire import echantillon

class EchantillonnageTests(unittest.TestCase):
    def test_reference_deterministe(self):
        self.assertEqual(echantillon(range(10), 4, 42), [1, 0, 4, 9])
        self.assertEqual(echantillon(range(20), 5, 7), echantillon(range(20), 5, 7))
    def test_proprietes_et_etat_global(self):
        avant = random.getstate()
        population = list(range(30))
        valeurs = echantillon(population, 20, 12)
        self.assertEqual(len(valeurs), len(set(valeurs)))
        self.assertTrue(set(valeurs) <= set(population))
        self.assertEqual(population, list(range(30)))
        self.assertEqual(random.getstate(), avant)
        self.assertEqual(echantillon([], 0), [])
    def test_erreurs(self):
        for taille in (-1, 4, 1.5, True):
            with self.assertRaises(ValueError): echantillon([1,2,3], taille)

if __name__ == '__main__': unittest.main()
