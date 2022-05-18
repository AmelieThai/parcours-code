import unittest
from parcours_profondeur import profondeur


class ProfondeurTests(unittest.TestCase):
    def test_ordre_et_cycle(self):
        graphe={'A':['B','C'],'B':['D'],'D':['A']}
        self.assertEqual(profondeur(graphe,'A'),['A','B','D','C'])

    def test_composante_et_destination_seule(self):
        self.assertEqual(profondeur({'A':['B'],'X':[]},'B'),['B'])
        self.assertEqual(profondeur({'A':['B'],'X':[]},'X'),['X'])

    def test_sommet_inconnu(self):
        with self.assertRaises(ValueError): profondeur({},'A')
        with self.assertRaises(ValueError): profondeur({'A':[]},'Z')


if __name__ == '__main__': unittest.main()
