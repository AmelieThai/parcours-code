import unittest
from regression_affine import ajuster

class RegressionTests(unittest.TestCase):
    def test_reference_exacte(self): self.assertEqual(ajuster([0, 1, 2], [1, 3, 5]), (2, 1))
    def test_residus_centres_et_orthogonaux(self):
        x, y = [0, 1, 2, 3], [1.1, 2.9, 5.1, 6.9]
        a, b = ajuster(x, y)
        residus = [v - (a*u + b) for u,v in zip(x,y)]
        self.assertAlmostEqual(sum(residus), 0)
        self.assertAlmostEqual(sum(u*r for u,r in zip(x,residus)), 0)
        self.assertEqual(ajuster([1, 2, 3], [5, 5, 5]), (0, 5))
    def test_erreurs(self):
        for args in (([], []), ([1], [2]), ([1,1], [2,3]), ([0,1], [2]), ([0,float('nan')], [1,2])):
            with self.assertRaises(ValueError): ajuster(*args)

if __name__ == '__main__': unittest.main()
