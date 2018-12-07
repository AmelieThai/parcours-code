import unittest
from atelier_boucles_sommes import somme_carres
from atelier_boucles_sommes import somme_geometrique

class AtelierTests(unittest.TestCase):
    def test_carres_reference(self):
        self.assertEqual(somme_carres(3),14)
        for n in range(20): self.assertEqual(somme_carres(n),n*(n+1)*(2*n+1)//6)
    def test_carres_contrats(self):
        for n in (-1,True,1.5):
            with self.assertRaises(ValueError): somme_carres(n)

    def test_geometrique_reference(self):
        self.assertEqual(somme_geometrique(2,4),15)
        self.assertEqual(somme_geometrique(1,5),5)
        self.assertEqual(somme_geometrique(-1,4),0)
    def test_geometrique_zero_et_erreurs(self):
        self.assertEqual(somme_geometrique(3,0),0)
        with self.assertRaises(ValueError): somme_geometrique(float('nan'),3)
        with self.assertRaises(ValueError): somme_geometrique(2,-1)

if __name__ == "__main__": unittest.main()
