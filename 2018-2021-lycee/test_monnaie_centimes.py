import unittest
from monnaie_centimes import repartir

class MonnaieTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(repartir(100, 3), [34, 33, 33])
    def test_conservation_et_equilibre(self):
        for montant in (0, 1, 23, 10000):
            for personnes in (1, 3, 10):
                parts = repartir(montant, personnes)
                self.assertEqual(sum(parts), montant)
                self.assertEqual(len(parts), personnes)
                self.assertLessEqual(max(parts) - min(parts), 1)
    def test_contrats(self):
        for args in ((-1, 2), (10, 0), (10.5, 2), (10, True)):
            with self.assertRaises(ValueError): repartir(*args)

if __name__ == '__main__': unittest.main()
