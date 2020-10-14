"""Tests du corrigé statistiques."""

import unittest
from statistiques import resume


class StatistiquesTest(unittest.TestCase):
    def test_effectif_pair_et_liste_preservee(self):
        valeurs = [16, 4, 12, 8]
        self.assertEqual(resume(valeurs), {
            "effectif": 4, "minimum": 4, "maximum": 16,
            "moyenne": 10, "mediane": 10,
        })
        self.assertEqual(valeurs, [16, 4, 12, 8])

    def test_moyenne_distincte_de_mediane(self):
        resultat = resume([100, 1, 2])
        self.assertEqual(resultat["mediane"], 2)
        self.assertAlmostEqual(resultat["moyenne"], 103 / 3)

    def test_singleton_negatifs_et_decimaux(self):
        self.assertEqual(resume([7])["mediane"], 7)
        self.assertEqual(resume([-2, -8, 4])["mediane"], -2)
        self.assertEqual(resume([1.5, 2.5])["moyenne"], 2)

    def test_vide_refuse(self):
        with self.assertRaises(ValueError):
            resume([])


if __name__ == "__main__":
    unittest.main()
