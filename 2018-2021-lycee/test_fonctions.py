"""Tests du corrigé fonctions."""

import unittest
from fonctions import tarif_billet


class FonctionsTest(unittest.TestCase):
    def test_frontieres_des_tranches(self):
        for age, tarif in [(0, 0), (5, 0), (6, 7), (17, 7), (18, 12), (99, 12)]:
            with self.subTest(age=age):
                self.assertEqual(tarif_billet(age), tarif)

    def test_age_invalide(self):
        for age in (-1, 6.5, "12", True):
            with self.subTest(age=age), self.assertRaises(ValueError):
                tarif_billet(age)


if __name__ == "__main__":
    unittest.main()
