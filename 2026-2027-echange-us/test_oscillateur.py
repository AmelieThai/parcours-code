import math
import unittest

from oscillateur import energie, simuler


class OscillateurTests(unittest.TestCase):
    def test_solution_harmonique_analytique(self):
        trajectoire = simuler(omega=2, x0=1.5, v0=-0.4, pas=0.01, nombre_pas=300)
        temps, x, v = trajectoire[-1]
        self.assertEqual(temps, 3)
        self.assertAlmostEqual(x, 1.5 * math.cos(2 * temps) - 0.2 * math.sin(2 * temps), places=7)
        self.assertAlmostEqual(v, -3 * math.sin(2 * temps) - 0.4 * math.cos(2 * temps), places=7)

    def test_ordre_quatre_par_raffinement(self):
        x_grossier = simuler(pas=0.2, nombre_pas=5)[-1][1]
        x_fin = simuler(pas=0.1, nombre_pas=10)[-1][1]
        rapport = abs(x_grossier - math.cos(1)) / abs(x_fin - math.cos(1))
        self.assertGreater(rapport, 13)
        self.assertLess(rapport, 20)

    def test_amortissement_et_energie(self):
        trajectoire = simuler(amortissement=0.3, pas=0.01, nombre_pas=1000)
        energies = [energie(x, v) for _, x, v in trajectoire]
        self.assertLess(energies[-1], energies[0] / 100)
        self.assertTrue(all(b <= a + 1e-12 for a, b in zip(energies, energies[1:])))

    def test_equilibre_et_zero_pas(self):
        self.assertEqual(simuler(x0=0, v0=0, nombre_pas=2), [(0, 0, 0), (0.01, 0, 0), (0.02, 0, 0)])
        self.assertEqual(simuler(x0=2, v0=3, nombre_pas=0), [(0, 2, 3)])

    def test_parametres_invalides(self):
        for parametres in ({"omega": 0}, {"pas": 0}, {"amortissement": -1},
                           {"nombre_pas": True}, {"nombre_pas": -1}, {"x0": math.nan}):
            with self.assertRaises(ValueError):
                simuler(**parametres)


if __name__ == "__main__":
    unittest.main()
