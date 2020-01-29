import unittest
from atelier_histogrammes import compter
from atelier_histogrammes import densites

class AtelierTests(unittest.TestCase):
    def test_comptage_reference(self):
        self.assertEqual(compter([0,1,2,3],[0,2,4]),[2,2])
        self.assertEqual(compter([0,2,4],[0,2,4]),[1,2])
    def test_comptage_bords_et_erreurs(self):
        self.assertEqual(compter([],[0,1]),[0])
        for valeurs,bornes in [([2],[0,1]),([0],[1,0]),([0],[0,0])]:
            with self.assertRaises(ValueError): compter(valeurs,bornes)

    def test_densites_reference_et_aire(self):
        d=densites([0,1,2,4],[0,2,6])
        self.assertEqual(d,[0.25,0.125]); self.assertEqual(d[0]*2+d[1]*4,1)
    def test_densites_vide_et_erreurs(self):
        with self.assertRaises(ValueError): densites([],[0,1])
        with self.assertRaises(ValueError): densites([float('nan')],[0,1])

if __name__ == "__main__": unittest.main()
