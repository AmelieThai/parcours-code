import unittest
from atelier_polynomes import evaluer
from atelier_polynomes import derivee

class AtelierTests(unittest.TestCase):
    def test_horner_reference(self): self.assertEqual(evaluer([1,2,3],2),17)
    def test_horner_vide_et_erreurs(self):
        self.assertEqual(evaluer([],12),0)
        self.assertEqual(evaluer([5],-10),5)
        with self.assertRaises(ValueError): evaluer([float('nan')],2)

    def test_derivee_reference(self):
        self.assertEqual(derivee([1,2,3]),[2,6])
        self.assertEqual(evaluer(derivee([0,0,0,1]),2),12)
    def test_derivee_constante_et_erreur(self):
        self.assertEqual(derivee([]),[0]); self.assertEqual(derivee([7]),[0])
        with self.assertRaises(ValueError): derivee([True])

if __name__ == "__main__": unittest.main()
