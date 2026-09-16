import math
import unittest
from filtre_fir import filtrer


class FIRTests(unittest.TestCase):
    def test_impulsion_et_reference(self):
        self.assertEqual(filtrer([1, 0, 0, 0], [1, 2, 3]), [1, 2, 3, 0])
        self.assertEqual(filtrer([1, 2, 3], [0.5, 0.5]), [0.5, 1.5, 2.5])

    def test_continu_vide_et_longueur(self):
        self.assertEqual(filtrer([4] * 4, [0.25] * 4), [1, 2, 3, 4])
        self.assertEqual(filtrer([], [1]), [])
        self.assertEqual(filtrer([5], [1, 2, 3]), [5])

    def test_invalides(self):
        for x, h in [([1], []), ([math.nan], [1]), ([1], [math.inf])]:
            with self.assertRaises(ValueError):
                filtrer(x, h)


if __name__ == "__main__":
    unittest.main()
