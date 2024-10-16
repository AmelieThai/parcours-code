import unittest
from budget_projet import bilan


class BudgetTests(unittest.TestCase):
    def test_total_exact(self):
        self.assertEqual(bilan([("A", 2, 1250), ("B", 3, 200)], 4000),
                         {"cout_centimes": 3100, "reste_centimes": 900, "depassement": False})

    def test_vide_egalite_et_depassement(self):
        self.assertEqual(bilan([], 0)["cout_centimes"], 0)
        self.assertFalse(bilan([("A", 1, 100)], 100)["depassement"])
        self.assertEqual(bilan([("A", 1, 101)], 100)["reste_centimes"], -1)

    def test_entrees_invalides(self):
        for lignes, budget in [([], -1), ([("A", True, 2)], 5), ([("", 1, 2)], 5), ([("A", 1, 1.5)], 5)]:
            with self.assertRaises(ValueError):
                bilan(lignes, budget)


if __name__ == "__main__":
    unittest.main()
