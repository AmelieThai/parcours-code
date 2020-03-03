import unittest
from atelier_quantiles import mediane
from atelier_quantiles import quantile

class AtelierTests(unittest.TestCase):
    def test_mediane_reference(self):
        self.assertEqual(mediane([9,1,3,5]),4); self.assertEqual(mediane([1,9,3]),3)
    def test_mediane_conservation_et_erreurs(self):
        v=[3,1,2]; self.assertEqual(mediane(v),2); self.assertEqual(v,[3,1,2])
        with self.assertRaises(ValueError): mediane([])

    def test_quantile_reference(self):
        self.assertEqual(quantile([0,10,20,30],0.25),7.5)
        self.assertEqual(quantile([0,10,20,30],0.5),15)
    def test_quantile_bords_et_erreurs(self):
        self.assertEqual(quantile([7],0.3),7)
        self.assertEqual(quantile([1,4],0),1); self.assertEqual(quantile([1,4],1),4)
        with self.assertRaises(ValueError): quantile([1,2],1.1)

if __name__ == "__main__": unittest.main()
