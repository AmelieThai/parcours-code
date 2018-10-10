"""Tests du corrigé calculs."""

import unittest
from calculs import prix_ttc


class CalculsTest(unittest.TestCase):
    def test_pourcentage_et_arrondi(self):
        self.assertEqual(prix_ttc(12.5), 15)
        self.assertEqual(prix_ttc(19.99, 5.5), 21.09)
        self.assertEqual(prix_ttc(0), 0)
        self.assertEqual(prix_ttc(8.75, 0), 8.75)

    def test_prix_ou_taux_negatif(self):
        for prix, taux in [(-1, 20), (10, -5)]:
            with self.subTest(prix=prix, taux=taux), self.assertRaises(ValueError):
                prix_ttc(prix, taux)


if __name__ == "__main__":
    unittest.main()
