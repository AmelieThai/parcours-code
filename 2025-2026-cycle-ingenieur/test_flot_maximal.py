import copy
import unittest
from flot_maximal import flot_maximal


class FlotTests(unittest.TestCase):
    def test_reseau_reference(self):
        graphe = {0: {1: 16, 2: 13}, 1: {2: 10, 3: 12}, 2: {1: 4, 4: 14},
                  3: {2: 9, 5: 20}, 4: {3: 7, 5: 4}, 5: {}}
        copie = copy.deepcopy(graphe)
        self.assertEqual(flot_maximal(graphe, 0, 5), 23)
        self.assertEqual(graphe, copie)

    def test_absence_chemin_et_arcs_opposes(self):
        self.assertEqual(flot_maximal({"S": {}, "T": {}}, "S", "T"), 0)
        self.assertEqual(flot_maximal({"S": {"A": 3}, "A": {"S": 2, "T": 2}, "T": {}}, "S", "T"), 2)

    def test_invalides(self):
        with self.assertRaises(ValueError):
            flot_maximal({"S": {"T": -1}}, "S", "T")
        with self.assertRaises(ValueError):
            flot_maximal({"S": {}}, "S", "S")
        with self.assertRaises(ValueError):
            flot_maximal({"S": {}}, "S", "X")


if __name__ == "__main__":
    unittest.main()
