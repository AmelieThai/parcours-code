"""Tests du corrigé integration."""

import math
import unittest
from integration import trapezes


class IntegrationTests(unittest.TestCase):
    def test_affine_exacte(self):
        self.assertAlmostEqual(trapezes(lambda x: 2 * x + 3, 0, 2, 7), 10)

    def test_convergence_quadratique(self):
        erreur_10 = abs(trapezes(lambda x: x * x, 0, 1, 10) - 1 / 3)
        erreur_20 = abs(trapezes(lambda x: x * x, 0, 1, 20) - 1 / 3)
        self.assertAlmostEqual(erreur_10 / erreur_20, 4)

    def test_bornes_inversees_et_egales(self):
        self.assertAlmostEqual(trapezes(math.sin, math.pi, 0, 1000), -2, places=5)
        self.assertEqual(trapezes(lambda x: x, 2, 2), 0)

    def test_parametres_invalides(self):
        for n in [0, -1, 2.5, True]:
            with self.assertRaises(ValueError):
                trapezes(lambda x: x, 0, 1, n)


if __name__ == "__main__":
    unittest.main()
