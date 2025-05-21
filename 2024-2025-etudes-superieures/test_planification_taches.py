import unittest
from planification_taches import ordonner


class PlanificationTests(unittest.TestCase):
    def test_dependances_et_determinisme(self):
        graphe = {"D": ["B", "C"], "C": ["A"], "B": ["A"], "A": []}
        self.assertEqual(ordonner(graphe), ["A", "B", "C", "D"])
        self.assertEqual(graphe["D"], ["B", "C"])

    def test_vide_independantes_et_doublons(self):
        self.assertEqual(ordonner({}), [])
        self.assertEqual(ordonner({"B": [], "A": []}), ["A", "B"])
        self.assertEqual(ordonner({"A": [], "B": ["A", "A"]}), ["A", "B"])

    def test_cycles_et_absence(self):
        for graphe in ({"A": ["B"], "B": ["A"]}, {"A": ["A"]}, {"A": ["X"]}):
            with self.assertRaises(ValueError):
                ordonner(graphe)


if __name__ == "__main__":
    unittest.main()
