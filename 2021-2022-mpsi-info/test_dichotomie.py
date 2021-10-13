"""Tests du corrigé dichotomie."""

import unittest
from dichotomie import chercher_premiere


class DichotomieTests(unittest.TestCase):
    def test_absence_et_bords(self):
        self.assertEqual(chercher_premiere([], 3), -1)
        self.assertEqual(chercher_premiere([2, 4, 8], 2), 0)
        self.assertEqual(chercher_premiere([2, 4, 8], 8), 2)
        for cible in (-3, 3, 20):
            self.assertEqual(chercher_premiere([2, 4, 8], cible), -1)

    def test_doublons_et_reference(self):
        donnees = [-2, -2, 0, 1, 1, 1, 8]
        for cible in range(-4, 11):
            attendu = donnees.index(cible) if cible in donnees else -1
            self.assertEqual(chercher_premiere(donnees, cible), attendu)


if __name__ == "__main__":
    unittest.main()
