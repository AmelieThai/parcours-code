import unittest
from atelier_chiffres import somme_chiffres


class AtelierTests(unittest.TestCase):
    def test_somme_reference(self): self.assertEqual(somme_chiffres(-2034),9)
    def test_somme_zero_et_erreurs(self):
        self.assertEqual(somme_chiffres(0),0)
        for n in (True,2.5,'12'):
            with self.assertRaises(ValueError): somme_chiffres(n)

if __name__ == "__main__": unittest.main()
