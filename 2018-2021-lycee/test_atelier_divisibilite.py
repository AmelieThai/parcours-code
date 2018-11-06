import unittest
from atelier_divisibilite import est_divisible


class AtelierTests(unittest.TestCase):
    def test_divisible_reference(self):
        self.assertTrue(est_divisible(42,7)); self.assertFalse(est_divisible(43,7))
        self.assertTrue(est_divisible(-42,7))
    def test_divisible_contrats(self):
        self.assertTrue(est_divisible(0,5))
        for args in [(2,0),(True,2),(2,1.5)]:
            with self.assertRaises(ValueError): est_divisible(*args)

if __name__ == "__main__": unittest.main()
