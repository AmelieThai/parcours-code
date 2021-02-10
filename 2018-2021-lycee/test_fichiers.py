"""Tests du corrigé fichiers."""

import tempfile
import unittest
from pathlib import Path
from fichiers import lire_mesures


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
