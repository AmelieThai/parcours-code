"""Tests du corrigé dijkstra."""

import math
import unittest
from dijkstra import distances_minimales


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


if __name__ == "__main__":
    unittest.main()
