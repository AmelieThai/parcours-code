"""Tests du corrigé recursivite."""

import unittest
from recursivite import puissance


class RecursiviteTests(unittest.TestCase):
    def test_resultats_contre_operateur_python(self):
        for base in (-3, -1, 0, 2, 1.5):
            for exposant in (0, 1, 2, 9, 20):
                self.assertEqual(puissance(base, exposant), base ** exposant)

    def test_grand_exposant_profondeur_limitee(self):
        self.assertEqual(puissance(2, 4096), 2 ** 4096)

    def test_contrat_entrees(self):
        with self.assertRaises(ValueError):
            puissance(2, -1)
        for invalide in (2.5, "3", True):
            with self.assertRaises(TypeError):
                puissance(2, invalide)


if __name__ == "__main__":
    unittest.main()
