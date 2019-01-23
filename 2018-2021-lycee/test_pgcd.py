import math
import unittest
from pgcd import pgcd

class PgcdTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(pgcd(84, 30), 6)
        self.assertEqual(pgcd(17, 13), 1)
    def test_signes_zero_et_reference_independante(self):
        for a in range(-10, 11):
            for b in range(-10, 11): self.assertEqual(pgcd(a, b), math.gcd(a, b))
    def test_entiers_requis(self):
        for a, b in ((2.5, 2), (3, '2'), (True, 2)):
            with self.assertRaises(ValueError): pgcd(a, b)

if __name__ == '__main__': unittest.main()
