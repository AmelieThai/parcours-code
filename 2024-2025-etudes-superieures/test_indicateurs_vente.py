import unittest
from fractions import Fraction
from indicateurs_vente import resumer_ventes


class VentesTests(unittest.TestCase):
    def test_grain_et_ponderation(self):
        self.assertEqual(resumer_ventes([(2, 100), (1, 400)]),
                         {"ca_centimes": 600, "commandes": 2, "unites": 3, "panier_moyen_centimes": 300})

    def test_vide_et_moyenne_exacte(self):
        self.assertEqual(resumer_ventes([])["commandes"], 0)
        self.assertEqual(resumer_ventes([(1, 1), (1, 0), (1, 0)])["panier_moyen_centimes"], Fraction(1, 3))

    def test_erreurs(self):
        for vente in [(0, 10), (1, -2), (True, 10), (1, 1.2)]:
            with self.assertRaises(ValueError):
                resumer_ventes([vente])


if __name__ == "__main__":
    unittest.main()
