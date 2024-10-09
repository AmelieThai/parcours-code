"""Tests du corrigé base_donnees."""

import sqlite3
import unittest
from base_donnees import ajouter, chercher_auteur, initialiser, marquer_lu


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
