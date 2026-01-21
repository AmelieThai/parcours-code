import math
import unittest
from descente_gradient import minimiser


class GradientTests(unittest.TestCase):
    def test_quadratique_analytique(self):
        x, iterations = minimiser(lambda x: 2 * (x - 3), -10)
        self.assertAlmostEqual(x, 3, places=7)
        self.assertGreater(iterations, 0)

    def test_point_stationnaire_et_non_convergence(self):
        self.assertEqual(minimiser(lambda x: 2 * x, 0, max_iterations=0), (0, 0))
        with self.assertRaises(RuntimeError):
            minimiser(lambda x: 2 * x, 1, pas=1, max_iterations=20)

    def test_parametres_et_gradient_invalides(self):
        with self.assertRaises(ValueError):
            minimiser(lambda x: x, 1, pas=0)
        with self.assertRaises(ArithmeticError):
            minimiser(lambda x: math.nan, 1)


if __name__ == "__main__":
    unittest.main()
