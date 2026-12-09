"""Tests de propriétés, de cas limites et de résultats connus."""
import math
import random
import unittest

from gauss import resoudre
from integration import trapezes
from filtrage import moyenne_glissante
from dijkstra import distances_minimales
from simulation import simuler_succes
from inventaire import Article, Inventaire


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


class IntegrationTests(unittest.TestCase):
    def test_affine_exacte(self):
        self.assertAlmostEqual(trapezes(lambda x: 2 * x + 3, 0, 2, 7), 10)

    def test_convergence_quadratique(self):
        erreur_10 = abs(trapezes(lambda x: x * x, 0, 1, 10) - 1 / 3)
        erreur_20 = abs(trapezes(lambda x: x * x, 0, 1, 20) - 1 / 3)
        self.assertAlmostEqual(erreur_10 / erreur_20, 4)

    def test_bornes_inversees_et_egales(self):
        self.assertAlmostEqual(trapezes(math.sin, math.pi, 0, 1000), -2, places=5)
        self.assertEqual(trapezes(lambda x: x, 2, 2), 0)

    def test_parametres_invalides(self):
        for n in [0, -1, 2.5, True]:
            with self.assertRaises(ValueError):
                trapezes(lambda x: x, 0, 1, n)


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


class DijkstraTests(unittest.TestCase):
    def test_detour_plus_court(self):
        d = distances_minimales({"A": {"B": 9, "C": 1}, "C": {"B": 2}, "D": {}}, "A")
        self.assertEqual(d["B"], 3)
        self.assertEqual(d["A"], 0)
        self.assertEqual(d["D"], math.inf)

    def test_cycles_poids_nul_et_sommets_non_comparables(self):
        d = distances_minimales({"A": {1: 0, "C": 0}, 1: {"A": 0}}, "A")
        self.assertEqual(d, {"A": 0, 1: 0, "C": 0})

    def test_validation_tout_le_graphe(self):
        with self.assertRaises(ValueError):
            distances_minimales({"A": {}, "B": {"C": -1}}, "A")
        with self.assertRaises(ValueError):
            distances_minimales({"A": {}}, "X")


class SimulationTests(unittest.TestCase):
    def test_reproductible_sans_modifier_generateur_global(self):
        avant = random.getstate()
        self.assertEqual(simuler_succes(0.3, 500, 7), simuler_succes(0.3, 500, 7))
        self.assertEqual(avant, random.getstate())

    def test_extremes(self):
        self.assertEqual(simuler_succes(0, 20).frequence, 0)
        self.assertEqual(simuler_succes(1, 20).frequence, 1)

    def test_loi_grands_nombres_experience_fixe(self):
        self.assertLess(abs(simuler_succes(0.3, 20000, 42).frequence - 0.3), 0.02)

    def test_invalide(self):
        for p, n in [(-0.1, 1), (1.1, 1), (math.nan, 1), (0.5, 0), (0.5, True)]:
            with self.assertRaises(ValueError):
                simuler_succes(p, n)


class InventaireTests(unittest.TestCase):
    def setUp(self):
        self.article = Article("PLA", "Bobine", 1990)
        self.stock = Inventaire()

    def test_flux_et_valeur(self):
        self.stock.ajouter(self.article, 3)
        self.stock.retirer("PLA", 2)
        self.assertEqual(self.stock.quantite("PLA"), 1)
        self.assertEqual(self.stock.valeur_centimes(), 1990)

    def test_retrait_refuse_sans_mutation(self):
        self.stock.ajouter(self.article)
        with self.assertRaises(ValueError):
            self.stock.retirer("PLA", 2)
        self.assertEqual(self.stock.quantite("PLA"), 1)

    def test_reference_coherente(self):
        self.stock.ajouter(self.article)
        with self.assertRaises(ValueError):
            self.stock.ajouter(Article("PLA", "Autre", 999))

    def test_instances_independantes(self):
        self.stock.ajouter(self.article)
        self.assertEqual(Inventaire().valeur_centimes(), 0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            Article("", "Bobine", 100)
        with self.assertRaises(ValueError):
            Article("A", "Bobine", -1)
        with self.assertRaises(ValueError):
            self.stock.ajouter(self.article, 1.5)
        with self.assertRaises(KeyError):
            self.stock.retirer("inconnu")


if __name__ == "__main__":
    unittest.main()
