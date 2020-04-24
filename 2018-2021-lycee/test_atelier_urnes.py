import unittest
from atelier_urnes import probabilite

class AtelierTests(unittest.TestCase):

    def test_probabilite_reference(self):
        from fractions import Fraction
        self.assertEqual(probabilite(3, 2, 1, 1), Fraction(3, 5))
        self.assertEqual(probabilite(1, 2, 2, 0), 0)
if __name__ == '__main__':
    unittest.main()
