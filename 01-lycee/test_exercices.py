"""Vérifie les cas usuels, les limites et les erreurs des six corrections."""

import importlib
import tempfile
import unittest
from pathlib import Path

# Fonctionne avec la découverte depuis ce dossier ou depuis sa racine parente,
# même si le nom du dossier pédagogique contient un tiret.
PREFIXE = f"{__package__}." if __package__ else ""
prix_ttc = importlib.import_module(PREFIXE + "calculs").prix_ttc
tarif_billet = importlib.import_module(PREFIXE + "fonctions").tarif_billet
relever_notes = importlib.import_module(PREFIXE + "listes").relever_notes
premier_indice = importlib.import_module(PREFIXE + "recherche").premier_indice
resume = importlib.import_module(PREFIXE + "statistiques").resume
lire_mesures = importlib.import_module(PREFIXE + "fichiers").lire_mesures


class CalculsTest(unittest.TestCase):
    def test_pourcentage_et_arrondi(self):
        self.assertEqual(prix_ttc(12.5), 15)
        self.assertEqual(prix_ttc(19.99, 5.5), 21.09)
        self.assertEqual(prix_ttc(0), 0)
        self.assertEqual(prix_ttc(8.75, 0), 8.75)

    def test_prix_ou_taux_negatif(self):
        for prix, taux in [(-1, 20), (10, -5)]:
            with self.subTest(prix=prix, taux=taux), self.assertRaises(ValueError):
                prix_ttc(prix, taux)


class FonctionsTest(unittest.TestCase):
    def test_frontieres_des_tranches(self):
        for age, tarif in [(0, 0), (5, 0), (6, 7), (17, 7), (18, 12), (99, 12)]:
            with self.subTest(age=age):
                self.assertEqual(tarif_billet(age), tarif)

    def test_age_invalide(self):
        for age in (-1, 6.5, "12", True):
            with self.subTest(age=age), self.assertRaises(ValueError):
                tarif_billet(age)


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


class RechercheTest(unittest.TestCase):
    def test_premiere_occurrence_et_extremites(self):
        self.assertEqual(premier_indice([4, 9, 2, 9], 9), 1)
        self.assertEqual(premier_indice([4, 9, 2], 4), 0)
        self.assertEqual(premier_indice([4, 9, 2], 2), 2)

    def test_absence_vide_et_textes(self):
        self.assertEqual(premier_indice([1, 2, 3], 8), -1)
        self.assertEqual(premier_indice([], 8), -1)
        self.assertEqual(premier_indice(["chat", "chien"], "chien"), 1)


class StatistiquesTest(unittest.TestCase):
    def test_effectif_pair_et_liste_preservee(self):
        valeurs = [16, 4, 12, 8]
        self.assertEqual(resume(valeurs), {
            "effectif": 4, "minimum": 4, "maximum": 16,
            "moyenne": 10, "mediane": 10,
        })
        self.assertEqual(valeurs, [16, 4, 12, 8])

    def test_moyenne_distincte_de_mediane(self):
        resultat = resume([100, 1, 2])
        self.assertEqual(resultat["mediane"], 2)
        self.assertAlmostEqual(resultat["moyenne"], 103 / 3)

    def test_singleton_negatifs_et_decimaux(self):
        self.assertEqual(resume([7])["mediane"], 7)
        self.assertEqual(resume([-2, -8, 4])["mediane"], -2)
        self.assertEqual(resume([1.5, 2.5])["moyenne"], 2)

    def test_vide_refuse(self):
        with self.assertRaises(ValueError):
            resume([])


class FichiersTest(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = Path(self.dossier.name) / "mesures.txt"

    def test_espaces_lignes_vides_et_decimaux(self):
        self.chemin.write_text(" 12.5 \n\n-2\n 0\n", encoding="utf-8")
        self.assertEqual(lire_mesures(self.chemin), [12.5, -2, 0])

    def test_fichier_vide(self):
        self.chemin.write_text("\n \n", encoding="utf-8")
        self.assertEqual(lire_mesures(self.chemin), [])

    def test_ligne_incorrecte_avec_numero_reel(self):
        self.chemin.write_text("12\n\npas un nombre\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "ligne 3"):
            lire_mesures(self.chemin)

    def test_fichier_absent(self):
        with self.assertRaises(FileNotFoundError):
            lire_mesures(self.chemin)


if __name__ == "__main__":
    unittest.main()
