"""Tests du corrigé recherche."""

import unittest
from recherche import premier_indice


class RechercheTest(unittest.TestCase):
    def test_premiere_occurrence_et_extremites(self):
        self.assertEqual(premier_indice([4, 9, 2, 9], 9), 1)
        self.assertEqual(premier_indice([4, 9, 2], 4), 0)
        self.assertEqual(premier_indice([4, 9, 2], 2), 2)

    def test_absence_vide_et_textes(self):
        self.assertEqual(premier_indice([1, 2, 3], 8), -1)
        self.assertEqual(premier_indice([], 8), -1)
        self.assertEqual(premier_indice(["chat", "chien"], "chien"), 1)


if __name__ == "__main__":
    unittest.main()
