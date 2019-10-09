"""Tests du corrigé listes."""

import unittest
from listes import relever_notes


class ListesTest(unittest.TestCase):
    def test_bonus_plafond_et_original_preserve(self):
        notes = [0, 12.5, 19, 20]
        resultat = relever_notes(notes, 2)
        self.assertEqual(resultat, [2, 14.5, 20, 20])
        self.assertEqual(notes, [0, 12.5, 19, 20])
        self.assertIsNot(resultat, notes)

    def test_liste_vide_et_bonus_nul(self):
        self.assertEqual(relever_notes([], 2), [])
        self.assertEqual(relever_notes([5, 20], 0), [5, 20])

    def test_note_ou_bonus_invalide(self):
        for notes, bonus in [([21], 0), ([-1], 2), ([10], -1)]:
            with self.subTest(notes=notes, bonus=bonus), self.assertRaises(ValueError):
                relever_notes(notes, bonus)


if __name__ == "__main__":
    unittest.main()
