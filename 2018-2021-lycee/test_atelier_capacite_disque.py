import unittest
from atelier_capacite_disque import fichiers_possibles
from atelier_capacite_disque import remplir

class AtelierTests(unittest.TestCase):
    def test_identiques_reference(self): self.assertEqual(fichiers_possibles(1000,300),3)
    def test_identiques_bords(self):
        self.assertEqual(fichiers_possibles(0,3),0)
        for args in [(-1,3),(1,0),(1,True)]:
            with self.assertRaises(ValueError): fichiers_possibles(*args)

    def test_remplir_reference(self):
        self.assertEqual(remplir(10,[4,3,5,1]),(2,3))
        self.assertEqual(remplir(10,[]),(0,10))
    def test_remplir_valide_tout_avant_arret(self):
        with self.assertRaises(ValueError): remplir(1,[2,-1])
        self.assertEqual(remplir(5,[5]),(1,0))

if __name__ == "__main__": unittest.main()
