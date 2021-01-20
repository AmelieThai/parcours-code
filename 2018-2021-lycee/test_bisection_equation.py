import math
import unittest
from bisection_equation import bissecter


class BisectionTests(unittest.TestCase):
    def test_racine_connue(self):
        self.assertAlmostEqual(bissecter(lambda x: x*x-2, 0, 2), math.sqrt(2), places=9)

    def test_racine_aux_bornes(self):
        self.assertEqual(bissecter(lambda x: x-1, 1, 3), 1)
        self.assertEqual(bissecter(lambda x: x-3, 1, 3), 3)

    def test_preconditions_et_convergence(self):
        for f,a,b in [(lambda x:x*x+1,-1,1),(lambda x:x,2,1),(lambda x:math.nan,0,1)]:
            with self.assertRaises(ValueError): bissecter(f,a,b)
        with self.assertRaises(RuntimeError): bissecter(lambda x:x*x-2,0,2,max_iterations=1)


if __name__ == '__main__': unittest.main()
