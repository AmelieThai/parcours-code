import unittest
from nombres_premiers import est_premier

class PremiersTests(unittest.TestCase):
    def test_liste_reference(self):
        self.assertEqual([n for n in range(30) if est_premier(n)], [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
    def test_limites_et_carres(self):
        for n in (-10, 0, 1, 49, 121, 169): self.assertFalse(est_premier(n))
        self.assertTrue(est_premier(97))
    def test_contrat(self):
        for n in (3.5, '7', True):
            with self.assertRaises(ValueError): est_premier(n)

if __name__ == '__main__': unittest.main()
