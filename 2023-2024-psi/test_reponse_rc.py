import math
import unittest
from reponse_rc import tension


class ReponseRCTests(unittest.TestCase):
    def test_origine_et_constante_de_temps(self):
        self.assertEqual(tension(0, 1000, 0.001, entree=5, initiale=2), 2)
        self.assertAlmostEqual(tension(1, 1000, 0.001), 1 - math.exp(-1))

    def test_charge_decharge_et_limite(self):
        valeurs = [tension(t, 1, 1) for t in range(6)]
        self.assertEqual(valeurs, sorted(valeurs))
        self.assertAlmostEqual(tension(100, 1, 1, entree=5), 5)
        self.assertAlmostEqual(tension(1, 1, 1, entree=0, initiale=2), 2 * math.exp(-1))

    def test_parametres_invalides(self):
        for t, r, c in [(-1, 1, 1), (0, 0, 1), (0, 1, -1), (math.nan, 1, 1)]:
            with self.assertRaises(ValueError):
                tension(t, r, c)

    def test_tres_petit_temps_sans_annulation(self):
        resultat = tension(1e-20, 1, 1)
        self.assertGreater(resultat, 0)
        self.assertAlmostEqual(resultat / 1e-20, 1)

    def test_origine_grandes_amplitudes_opposees(self):
        self.assertEqual(tension(0, 1, 1, entree=1e308, initiale=-1e308), -1e308)


if __name__ == "__main__":
    unittest.main()
