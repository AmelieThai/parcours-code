"""Tests du corrigé complexite."""

import math
import unittest
from complexite import experience, recherche_dichotomique, recherche_lineaire


class ComplexiteTests(unittest.TestCase):
    def test_recherches_trouvent_les_memes_valeurs(self):
        donnees = list(range(0, 100, 2))
        for cible in (-1, 0, 24, 98, 99):
            attendu = donnees.index(cible) if cible in donnees else -1
            self.assertEqual(recherche_lineaire(donnees, cible)[0], attendu)
            self.assertEqual(recherche_dichotomique(donnees, cible)[0], attendu)

    def test_evolution_lineaire_et_logarithmique(self):
        for taille, lineaire, dichotomie in experience((0, 1, 16, 256, 4096)):
            self.assertEqual(lineaire, taille)
            borne = math.floor(math.log2(taille)) + 1 if taille else 0
            self.assertLessEqual(dichotomie, borne)
        for invalide in (-1, 2.5, True):
            with self.assertRaises(ValueError):
                experience((invalide,))


if __name__ == "__main__":
    unittest.main()
