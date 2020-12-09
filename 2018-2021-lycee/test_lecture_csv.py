from pathlib import Path
import tempfile
import unittest
from lecture_csv import lire_colonne

class CsvTests(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = Path(self.dossier.name) / 'mesures.csv'
    def test_reference(self):
        self.chemin.write_text('valeur,unite\n12.5,V\n-2,V\n', encoding='utf-8')
        self.assertEqual(lire_colonne(self.chemin), [12.5, -2])
    def test_entete_seul_et_colonne_personnalisee(self):
        self.chemin.write_text('temperature\n', encoding='utf-8')
        self.assertEqual(lire_colonne(self.chemin, 'temperature'), [])
        with self.assertRaises(ValueError): lire_colonne(self.chemin)
    def test_erreurs_de_ligne_et_fichier(self):
        for valeur in ('pas-un-nombre', 'nan', 'inf'):
            self.chemin.write_text('valeur\n1\n'+valeur+'\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'ligne 3'): lire_colonne(self.chemin)
        with self.assertRaises(FileNotFoundError): lire_colonne(self.chemin.with_name('absent.csv'))

if __name__ == '__main__': unittest.main()
