import unittest
from atelier_validation_donnees import valider_note


class AtelierTests(unittest.TestCase):
    def test_note_reference(self):
        self.assertEqual(valider_note(12),12.0); self.assertEqual(valider_note(0),0); self.assertEqual(valider_note(20),20)
    def test_note_erreurs(self):
        for valeur in (-1,21,True,None,'12',float('nan')):
            with self.assertRaises(ValueError): valider_note(valeur)

if __name__ == "__main__": unittest.main()
