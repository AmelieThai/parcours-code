from fractions import Fraction
import unittest
from probabilites_des import loi_somme

class DesTests(unittest.TestCase):
    def test_reference_deux_des(self):
        loi = loi_somme(2)
        self.assertEqual(loi[7], Fraction(1, 6))
        self.assertEqual(loi[2], Fraction(1, 36))
        self.assertEqual(loi[12], Fraction(1, 36))
    def test_masse_symetrie_et_limites(self):
        self.assertEqual(loi_somme(0), {0: Fraction(1)})
        self.assertEqual(loi_somme(3, 1), {3: Fraction(1)})
        loi = loi_somme(3, 4)
        self.assertEqual(sum(loi.values()), 1)
        for k, p in loi.items(): self.assertEqual(p, loi[15-k])
    def test_erreurs(self):
        for args in ((-1, 6), (2, 0), (2.5, 6), (True, 6)):
            with self.assertRaises(ValueError): loi_somme(*args)

if __name__ == '__main__': unittest.main()
