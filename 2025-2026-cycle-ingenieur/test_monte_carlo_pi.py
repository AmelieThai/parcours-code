import math
import random
import unittest
from monte_carlo_pi import estimer_pi


class MonteCarloTests(unittest.TestCase):
    def test_reference_statistique_deterministe(self):
        self.assertLess(abs(estimer_pi(100000, 42) - math.pi), 0.02)

    def test_reproductibilite_bornes_et_generateur_local(self):
        etat = random.getstate()
        self.assertEqual(estimer_pi(1000, 7), estimer_pi(1000, 7))
        self.assertEqual(etat, random.getstate())
        self.assertTrue(0 <= estimer_pi(1, 3) <= 4)

    def test_nombre_tirages_invalide(self):
        for n in (0, -1, 2.5, True):
            with self.assertRaises(ValueError):
                estimer_pi(n)


if __name__ == "__main__":
    unittest.main()
