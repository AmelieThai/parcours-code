import unittest
from atelier_fractions import simplifier
from atelier_fractions import additionner

class AtelierTests(unittest.TestCase):
    def test_reduction_reference(self):
        self.assertEqual(simplifier(6,-8),(-3,4)); self.assertEqual(simplifier(0,-8),(0,1))
    def test_reduction_erreurs(self):
        for args in [(1,0),(1.5,2),(True,2)]:
            with self.assertRaises(ValueError): simplifier(*args)

    def test_addition_reference(self):
        self.assertEqual(additionner(1,2,1,3),(5,6))
        self.assertEqual(additionner(1,2,-1,2),(0,1))
    def test_addition_signes_et_erreurs(self):
        self.assertEqual(additionner(1,-3,1,6),(-1,6))
        with self.assertRaises(ValueError): additionner(1,2,3,0)

if __name__ == "__main__": unittest.main()
