"""Tests du corrigé gauss."""

import unittest
from gauss import resoudre


class GaussTests(unittest.TestCase):
    def test_pivot_et_residu(self):
        a, b = [[0, 2, 1], [1, 1, 0], [2, 0, 1]], [7, 3, 5]
        copie = [ligne[:] for ligne in a]
        x = resoudre(a, b)
        for ligne, valeur in zip(a, b):
            self.assertAlmostEqual(sum(c * v for c, v in zip(ligne, x)), valeur)
        self.assertEqual(a, copie)

    def test_singulier(self):
        with self.assertRaises(ValueError):
            resoudre([[1, 2], [2, 4]], [3, 6])

    def test_dimensions(self):
        for a, b in [([], []), ([[1, 2]], [1]), ([[1]], [])]:
            with self.assertRaises(ValueError):
                resoudre(a, b)


if __name__ == "__main__":
    unittest.main()
