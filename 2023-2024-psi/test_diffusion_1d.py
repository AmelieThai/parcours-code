import unittest
from diffusion_1d import diffuser


class DiffusionTests(unittest.TestCase):
    def test_impulsion_reference(self):
        self.assertEqual(diffuser([0, 0, 1, 0, 0], 1, 0.25, 1), [0, 0.25, 0.5, 0.25, 0])

    def test_constant_bords_et_maximum(self):
        self.assertEqual(diffuser([7] * 5, 1, 0.5, 1, 20), [7] * 5)
        entree = [0, 4, 1, 2, 0]
        sortie = diffuser(entree, 1, 0.2, 1, 30)
        self.assertEqual((sortie[0], sortie[-1]), (0, 0))
        self.assertTrue(all(0 <= x <= 4 for x in sortie))
        self.assertEqual(entree, [0, 4, 1, 2, 0])

    def test_stabilite_et_entrees(self):
        for arguments in [([0, 1, 0], 1, 0.6, 1), ([1, 2], 1, 0.1, 1), ([0, 1, 0], -1, 0.1, 1)]:
            with self.assertRaises(ValueError):
                diffuser(*arguments)
        with self.assertRaises(ValueError):
            diffuser([0, 1, 0], 1, 0.1, 1, True)


if __name__ == "__main__":
    unittest.main()
