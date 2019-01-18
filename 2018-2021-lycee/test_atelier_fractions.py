import unittest
from atelier_fractions import simplifier


class AtelierTests(unittest.TestCase):
    def test_reduction_reference(self):
        self.assertEqual(simplifier(6,-8),(-3,4)); self.assertEqual(simplifier(0,-8),(0,1))
    def test_reduction_erreurs(self):
        for args in [(1,0),(1.5,2),(True,2)]:
            with self.assertRaises(ValueError): simplifier(*args)

if __name__ == "__main__": unittest.main()
