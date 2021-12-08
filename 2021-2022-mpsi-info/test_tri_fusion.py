"""Tests du corrigé tri_fusion."""

import random
import unittest
from tri_fusion import fusionner, trier


class TriFusionTests(unittest.TestCase):
    def test_contre_reference_sur_entrees_variees(self):
        rng = random.Random(42)
        exemples = [[], [1], list(range(50)), list(range(50, 0, -1))]
        exemples.extend([[rng.randrange(-20, 21) for _ in range(n)] for n in (2, 7, 64, 101)])
        for donnees in exemples:
            copie = donnees.copy()
            self.assertEqual(trier(donnees), sorted(donnees))
            self.assertEqual(donnees, copie, "L'entrée ne doit pas être modifiée.")

    def test_fusion_epuise_les_deux_cotes(self):
        self.assertEqual(fusionner([], [1, 2]), [1, 2])
        self.assertEqual(fusionner([1, 2], []), [1, 2])
        self.assertEqual(fusionner([1, 3, 3], [2, 3]), [1, 2, 3, 3, 3])


if __name__ == "__main__":
    unittest.main()
