import unittest
from atelier_urnes import probabilite
from atelier_urnes import loi_rouges

class AtelierTests(unittest.TestCase):
    def test_probabilite_reference(self):
        from fractions import Fraction
        self.assertEqual(probabilite(3,2,1,1),Fraction(3,5))
        self.assertEqual(probabilite(1,2,2,0),0)
    def test_probabilite_bords_et_erreurs(self):
        self.assertEqual(probabilite(0,0,0,0),1)
        with self.assertRaises(ValueError): probabilite(-1,2,1,0)

    def test_loi_reference_et_masse(self):
        from fractions import Fraction
        self.assertEqual(loi_rouges(2,2,2),{0:Fraction(1,6),1:Fraction(2,3),2:Fraction(1,6)})
        self.assertEqual(sum(loi_rouges(4,7,5).values()),1)
    def test_loi_limites(self):
        self.assertEqual(loi_rouges(0,0,0),{0:1})
        with self.assertRaises(ValueError): loi_rouges(1,1,3)
        with self.assertRaises(ValueError): loi_rouges(1,1,True)

if __name__ == "__main__": unittest.main()
