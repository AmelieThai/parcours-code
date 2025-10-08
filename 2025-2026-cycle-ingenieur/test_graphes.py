"""Tests du corrigé graphes."""

import unittest
from graphes import plus_court_chemin


class GraphesTests(unittest.TestCase):
    def test_chemin_minimal_malgre_cycles(self):
        graphe = {"A": ["B", "C"], "B": ["A", "D"], "C": ["E"], "D": ["E"], "E": []}
        self.assertEqual(plus_court_chemin(graphe, "A", "E"), ["A", "C", "E"])
        self.assertEqual(plus_court_chemin(graphe, "A", "A"), ["A"])
        self.assertIsNone(plus_court_chemin(graphe, "E", "A"))

    def test_voisin_sans_entree_et_sommet_inconnu(self):
        self.assertEqual(plus_court_chemin({"A": ["B"]}, "A", "B"), ["A", "B"])
        self.assertEqual(plus_court_chemin({None: [1]}, None, 1), [None, 1])
        with self.assertRaises(ValueError):
            plus_court_chemin({"A": []}, "A", "X")


if __name__ == "__main__":
    unittest.main()
