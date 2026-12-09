"""Vérifications des résultats et des cas limites des six corrections."""

import math
import random
import sqlite3
import unittest

from base_donnees import ajouter, chercher_auteur, initialiser, marquer_lu
from complexite import experience, recherche_dichotomique, recherche_lineaire
from dichotomie import chercher_premiere
from graphes import plus_court_chemin
from recursivite import puissance
from tri_fusion import fusionner, trier


class DichotomieTests(unittest.TestCase):
    def test_absence_et_bords(self):
        self.assertEqual(chercher_premiere([], 3), -1)
        self.assertEqual(chercher_premiere([2, 4, 8], 2), 0)
        self.assertEqual(chercher_premiere([2, 4, 8], 8), 2)
        for cible in (-3, 3, 20):
            self.assertEqual(chercher_premiere([2, 4, 8], cible), -1)

    def test_doublons_et_reference(self):
        donnees = [-2, -2, 0, 1, 1, 1, 8]
        for cible in range(-4, 11):
            attendu = donnees.index(cible) if cible in donnees else -1
            self.assertEqual(chercher_premiere(donnees, cible), attendu)


class TriFusionTests(unittest.TestCase):
    def test_contre_reference_sur_entrees_variees(self):
        rng = random.Random(42)
        exemples = [[], [1], list(range(50)), list(range(50, 0, -1))]
        exemples.extend([[rng.randrange(-20, 21) for _ in range(n)] for n in (2, 7, 64, 101)])
        for donnees in exemples:
            copie = donnees.copy()
            self.assertEqual(trier(donnees), sorted(donnees))
            self.assertEqual(donnees, copie, "L'entrée ne doit pas être modifiée.")

    def test_fusion_epuise_les_deux_cotes(self):
        self.assertEqual(fusionner([], [1, 2]), [1, 2])
        self.assertEqual(fusionner([1, 2], []), [1, 2])
        self.assertEqual(fusionner([1, 3, 3], [2, 3]), [1, 2, 3, 3, 3])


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


class GraphesTests(unittest.TestCase):
    def test_chemin_minimal_malgre_cycles(self):
        graphe = {"A": ["B", "C"], "B": ["A", "D"], "C": ["E"], "D": ["E"], "E": []}
        self.assertEqual(plus_court_chemin(graphe, "A", "E"), ["A", "C", "E"])
        self.assertEqual(plus_court_chemin(graphe, "A", "A"), ["A"])
        self.assertIsNone(plus_court_chemin(graphe, "E", "A"))

    def test_voisin_sans_entree_et_sommet_inconnu(self):
        self.assertEqual(plus_court_chemin({"A": ["B"]}, "A", "B"), ["A", "B"])
        self.assertEqual(plus_court_chemin({None: [1]}, None, 1), [None, 1])
        with self.assertRaises(ValueError):
            plus_court_chemin({"A": []}, "A", "X")


class BaseDonneesTests(unittest.TestCase):
    def setUp(self):
        self.connexion = sqlite3.connect(":memory:")
        initialiser(self.connexion)

    def tearDown(self):
        self.connexion.close()

    def test_ajout_recherche_et_mise_a_jour(self):
        numero = ajouter(self.connexion, "Zèbre", "Auteur A")
        ajouter(self.connexion, "Algorithmes", "Auteur A")
        ajouter(self.connexion, "Autre", "Auteur B")
        marquer_lu(self.connexion, numero)
        livres = chercher_auteur(self.connexion, "Auteur A")
        self.assertEqual([ligne[1] for ligne in livres], ["Algorithmes", "Zèbre"])
        self.assertEqual([ligne[3] for ligne in livres], [0, 1])

    def test_parametres_ne_deviennent_pas_du_sql(self):
        texte = "O'Neil'); DROP TABLE livres; --"
        ajouter(self.connexion, "Un titre", texte)
        self.assertEqual(len(chercher_auteur(self.connexion, texte)), 1)
        self.assertEqual(chercher_auteur(self.connexion, "' OR 1=1 --"), [])
        self.assertEqual(self.connexion.execute("SELECT COUNT(*) FROM livres").fetchone()[0], 1)

    def test_erreurs_et_schema_reentrant(self):
        initialiser(self.connexion)
        with self.assertRaises(ValueError):
            ajouter(self.connexion, " ", "Auteur")
        with self.assertRaises(LookupError):
            marquer_lu(self.connexion, 999)


if __name__ == "__main__":
    unittest.main()
