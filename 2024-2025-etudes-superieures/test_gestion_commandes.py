import unittest
from gestion_commandes import traiter


class CommandesTests(unittest.TestCase):
    def test_plusieurs_articles_et_immutabilite(self):
        stock = {"A": 5, "B": 2}
        self.assertEqual(traiter(stock, {"A": 3, "B": 2}), {"A": 2, "B": 0})
        self.assertEqual(stock, {"A": 5, "B": 2})

    def test_refus_atomique_et_reference_inconnue(self):
        stock = {"A": 2, "B": 1}
        with self.assertRaises(ValueError):
            traiter(stock, {"A": 1, "B": 2})
        self.assertEqual(stock, {"A": 2, "B": 1})
        with self.assertRaises(KeyError):
            traiter(stock, {"X": 1})

    def test_vide_et_validation(self):
        self.assertEqual(traiter({"A": 0}, {}), {"A": 0})
        for quantite in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                traiter({"A": 2}, {"A": quantite})


if __name__ == "__main__":
    unittest.main()
