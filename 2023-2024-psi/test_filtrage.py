"""Tests du corrigé filtrage."""

import unittest
from filtrage import moyenne_glissante


class FiltrageTests(unittest.TestCase):
    def test_fenetres(self):
        self.assertEqual(moyenne_glissante([1, 2, 3, 4, 5], 3), [2, 3, 4])

    def test_signal_constant(self):
        self.assertEqual(moyenne_glissante([7] * 10, 4), [7] * 7)

    def test_bords_et_iterateur(self):
        self.assertEqual(moyenne_glissante(iter([1, 2]), 1), [1, 2])
        self.assertEqual(moyenne_glissante([1, 2], 3), [])
        self.assertEqual(moyenne_glissante([], 2), [])

    def test_invalide(self):
        with self.assertRaises(ValueError):
            moyenne_glissante([1], 0)
        with self.assertRaises(ValueError):
            moyenne_glissante([float("nan")], 1)


if __name__ == "__main__":
    unittest.main()
