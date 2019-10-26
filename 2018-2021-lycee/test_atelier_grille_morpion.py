import unittest
from atelier_grille_morpion import gagnant
from atelier_grille_morpion import coups_gagnants

class AtelierTests(unittest.TestCase):
    def test_gagnant_reference(self):
        self.assertEqual(gagnant([['X','X','X'],['','',''],['','','']]),'X')
        self.assertEqual(gagnant([['O','',''],['','O',''],['','','O']]),'O')
    def test_gagnant_vide_et_erreurs(self):
        self.assertIsNone(gagnant([['']*3 for _ in range(3)]))
        with self.assertRaises(ValueError): gagnant([['X']])
        with self.assertRaises(ValueError): gagnant([['X']*3,['O']*3,['']*3])

    def test_coups_reference_et_non_mutation(self):
        g=[['X','X',''],['O','',''],['O','','']]
        copie=[ligne[:] for ligne in g]
        self.assertEqual(coups_gagnants(g,'X'),[(0,2)]); self.assertEqual(g,copie)
    def test_coups_partie_finie_et_erreur(self):
        self.assertEqual(coups_gagnants([['X']*3,['']*3,['']*3],'O'),[])
        with self.assertRaises(ValueError): coups_gagnants([['']*3 for _ in range(3)],'Z')

if __name__ == "__main__": unittest.main()
