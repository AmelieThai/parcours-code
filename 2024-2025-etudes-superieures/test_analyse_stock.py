import math
import unittest
from analyse_stock import reapprovisionnement


class StockTests(unittest.TestCase):
    def test_reference_arrondi_superieur(self):
        self.assertEqual(reapprovisionnement(4, 2.5, 3, 2), {"seuil": 10, "a_commander": 6})

    def test_stock_suffisant_et_demande_nulle(self):
        self.assertEqual(reapprovisionnement(20, 2, 3)["a_commander"], 0)
        self.assertEqual(reapprovisionnement(0, 0, 0), {"seuil": 0, "a_commander": 0})

    def test_invalides(self):
        for args in [(-1, 2, 3), (1, math.nan, 3), (1, -1, 3), (1, 2, True)]:
            with self.assertRaises(ValueError):
                reapprovisionnement(*args)


if __name__ == "__main__":
    unittest.main()
