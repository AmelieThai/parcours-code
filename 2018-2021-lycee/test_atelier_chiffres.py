import unittest
from atelier_chiffres import somme_chiffres
from atelier_chiffres import est_armstrong

class AtelierTests(unittest.TestCase):
    def test_somme_reference(self): self.assertEqual(somme_chiffres(-2034),9)
    def test_somme_zero_et_erreurs(self):
        self.assertEqual(somme_chiffres(0),0)
        for n in (True,2.5,'12'):
            with self.assertRaises(ValueError): somme_chiffres(n)

    def test_armstrong_reference(self):
        for n in (0,1,9,153,370,407): self.assertTrue(est_armstrong(n))
        self.assertFalse(est_armstrong(154))
    def test_armstrong_contrats(self):
        for n in (-153,True,1.5):
            with self.assertRaises(ValueError): est_armstrong(n)

if __name__ == "__main__": unittest.main()
