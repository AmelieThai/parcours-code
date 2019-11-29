import unittest
from atelier_matrices import transposee
from atelier_matrices import multiplier

class AtelierTests(unittest.TestCase):
    def test_transposee_reference(self): self.assertEqual(transposee([[1,2,3],[4,5,6]]),[[1,4],[2,5],[3,6]])
    def test_transposee_bords_et_erreurs(self):
        self.assertEqual(transposee([]),[])
        with self.assertRaises(ValueError): transposee([[1],[2,3]])
        with self.assertRaises(ValueError): transposee([[float('nan')]])

    def test_produit_reference(self):
        self.assertEqual(multiplier([[1,2],[3,4]],[[2,0],[0,2]]),[[2,4],[6,8]])
        self.assertEqual(multiplier([[1,2,3]],[[1],[2],[3]]),[[14]])
    def test_produit_identite_et_dimensions(self):
        a=[[1,2],[3,4]]
        self.assertEqual(multiplier(a,[[1,0],[0,1]]),a)
        with self.assertRaises(ValueError): multiplier([[1,2]],[[1,2]])
        with self.assertRaises(ValueError): multiplier([],[])

if __name__ == "__main__": unittest.main()
