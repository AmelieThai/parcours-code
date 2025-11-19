import math
import unittest
from kruskal import arbre_couvrant


class KruskalTests(unittest.TestCase):
    def test_reference_et_absence_de_cycle(self):
        aretes = [(0, 1, 1), (1, 2, 2), (2, 3, 1), (0, 3, 4), (0, 2, 3)]
        arbre, total = arbre_couvrant(4, aretes)
        self.assertEqual(total, 4)
        self.assertEqual(len(arbre), 3)
        self.assertEqual(len(aretes), 5)

    def test_negatifs_boucle_vide_et_singleton(self):
        self.assertEqual(arbre_couvrant(2, [(0, 0, -10), (0, 1, -2)])[1], -2)
        self.assertEqual(arbre_couvrant(0, []), ([], 0))
        self.assertEqual(arbre_couvrant(1, []), ([], 0))

    def test_erreurs(self):
        for n, aretes in [(3, [(0, 1, 2)]), (2, [(0, 2, 1)]), (2, [(0, 1, math.nan)])]:
            with self.assertRaises(ValueError):
                arbre_couvrant(n, aretes)


if __name__ == "__main__":
    unittest.main()
