import math
import unittest
from decomposition_entiers import facteurs_premiers

class DecompositionTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(facteurs_premiers(360), [2, 2, 2, 3, 3, 5])
    def test_un_premier_et_produit(self):
        self.assertEqual(facteurs_premiers(1), [])
        self.assertEqual(facteurs_premiers(97), [97])
        for n in range(1, 200):
            facteurs = facteurs_premiers(n)
            self.assertEqual(math.prod(facteurs), n)
            self.assertEqual(facteurs, sorted(facteurs))
            for p in facteurs: self.assertFalse(any(p % d == 0 for d in range(2, p)))
    def test_erreurs(self):
        for n in (0, -1, 2.5, True):
            with self.assertRaises(ValueError): facteurs_premiers(n)

if __name__ == '__main__': unittest.main()
