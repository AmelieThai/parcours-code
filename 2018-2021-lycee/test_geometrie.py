import math
import unittest
from geometrie import aire_disque, diagonale_rectangle

class GeometrieTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(diagonale_rectangle(3, 4), 5)
        self.assertAlmostEqual(aire_disque(2), 4 * math.pi)
    def test_zero_et_symetrie(self):
        self.assertEqual(aire_disque(0), 0)
        self.assertEqual(diagonale_rectangle(0, 7), 7)
        self.assertEqual(diagonale_rectangle(5, 12), diagonale_rectangle(12, 5))
    def test_longueurs_invalides(self):
        for n in (-1, math.nan, math.inf, True):
            with self.assertRaises(ValueError): aire_disque(n)
        with self.assertRaises(ValueError): diagonale_rectangle(2, -1)

if __name__ == '__main__': unittest.main()
