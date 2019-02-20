import unittest
from atelier_polynomes import evaluer


class AtelierTests(unittest.TestCase):
    def test_horner_reference(self): self.assertEqual(evaluer([1,2,3],2),17)
    def test_horner_vide_et_erreurs(self):
        self.assertEqual(evaluer([],12),0)
        self.assertEqual(evaluer([5],-10),5)
        with self.assertRaises(ValueError): evaluer([float('nan')],2)

if __name__ == "__main__": unittest.main()
