import math
import unittest
from convolutions import convoluer


class ConvolutionTests(unittest.TestCase):
    def test_reference_et_commutativite(self):
        self.assertEqual(convoluer([1, 2], [3, 4]), [3, 10, 8])
        self.assertEqual(convoluer([3, 4], [1, 2]), [3, 10, 8])

    def test_impulsion_vide_et_conservation_somme(self):
        self.assertEqual(convoluer([2, -1, 4], [1]), [2, -1, 4])
        self.assertEqual(convoluer([], [1]), [])
        self.assertAlmostEqual(sum(convoluer([1, 2, 3], [0.25, 0.75])), 6)

    def test_non_fini(self):
        for invalide in (math.nan, math.inf):
            with self.assertRaises(ValueError):
                convoluer([1, invalide], [1])


if __name__ == "__main__":
    unittest.main()
