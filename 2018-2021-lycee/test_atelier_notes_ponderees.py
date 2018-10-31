import unittest
from atelier_notes_ponderees import moyenne
from atelier_notes_ponderees import necessaire

class AtelierTests(unittest.TestCase):
    def test_moyenne_reference(self): self.assertEqual(moyenne([10,16],[1,2]),14)
    def test_moyenne_contrats(self):
        for args in [([],[]),([10],[0]),([21],[1]),([10,12],[1])]:
            with self.assertRaises(ValueError): moyenne(*args)

    def test_necessaire_reference(self):
        self.assertEqual(necessaire([10],[1],12,1),14)
        self.assertEqual(necessaire([0],[3],20,1),80)
    def test_necessaire_verification_et_erreur(self):
        note=necessaire([12,15],[1,2],14,2)
        self.assertAlmostEqual(moyenne([12,15,note],[1,2,2]),14)
        with self.assertRaises(ValueError): necessaire([10],[1],12,0)

if __name__ == "__main__": unittest.main()
