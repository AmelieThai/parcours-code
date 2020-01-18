import unittest
from atelier_histogrammes import compter


class AtelierTests(unittest.TestCase):
    def test_comptage_reference(self):
        self.assertEqual(compter([0,1,2,3],[0,2,4]),[2,2])
        self.assertEqual(compter([0,2,4],[0,2,4]),[1,2])
    def test_comptage_bords_et_erreurs(self):
        self.assertEqual(compter([],[0,1]),[0])
        for valeurs,bornes in [([2],[0,1]),([0],[1,0]),([0],[0,0])]:
            with self.assertRaises(ValueError): compter(valeurs,bornes)

if __name__ == "__main__": unittest.main()
