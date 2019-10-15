import unittest
from atelier_grille_morpion import gagnant


class AtelierTests(unittest.TestCase):
    def test_gagnant_reference(self):
        self.assertEqual(gagnant([['X','X','X'],['','',''],['','','']]),'X')
        self.assertEqual(gagnant([['O','',''],['','O',''],['','','O']]),'O')
    def test_gagnant_vide_et_erreurs(self):
        self.assertIsNone(gagnant([['']*3 for _ in range(3)]))
        with self.assertRaises(ValueError): gagnant([['X']])
        with self.assertRaises(ValueError): gagnant([['X']*3,['O']*3,['']*3])

if __name__ == "__main__": unittest.main()
