import unittest
from atelier_divisibilite import est_divisible

class AtelierTests(unittest.TestCase):

    def test_divisible_reference(self):
        self.assertTrue(est_divisible(42, 7))
        self.assertFalse(est_divisible(43, 7))
        self.assertTrue(est_divisible(-42, 7))
if __name__ == '__main__':
    unittest.main()
