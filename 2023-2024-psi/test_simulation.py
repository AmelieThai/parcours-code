"""Tests du corrigé simulation."""

import math
import random
import unittest
from simulation import simuler_succes


class SimulationTests(unittest.TestCase):
    def test_reproductible_sans_modifier_generateur_global(self):
        avant = random.getstate()
        self.assertEqual(simuler_succes(0.3, 500, 7), simuler_succes(0.3, 500, 7))
        self.assertEqual(avant, random.getstate())

    def test_extremes(self):
        self.assertEqual(simuler_succes(0, 20).frequence, 0)
        self.assertEqual(simuler_succes(1, 20).frequence, 1)

    def test_loi_grands_nombres_experience_fixe(self):
        self.assertLess(abs(simuler_succes(0.3, 20000, 42).frequence - 0.3), 0.02)

    def test_invalide(self):
        for p, n in [(-0.1, 1), (1.1, 1), (math.nan, 1), (0.5, 0), (0.5, True)]:
            with self.assertRaises(ValueError):
                simuler_succes(p, n)


if __name__ == "__main__":
    unittest.main()
