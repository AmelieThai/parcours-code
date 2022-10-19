import math
import unittest
from methode_newton import newton


class NewtonTests(unittest.TestCase):
    def test_reference(self):
        self.assertAlmostEqual(newton(lambda x:x*x-2,lambda x:2*x,1),math.sqrt(2),places=9)

    def test_point_deja_racine(self):
        self.assertEqual(newton(lambda x:x*x,lambda x:2*x,0),0)

    def test_convergence_sur_derniere_iteration(self):
        self.assertEqual(newton(lambda x:x-1,lambda x:1,0,max_iterations=1),1)

    def test_echecs_controles(self):
        with self.assertRaises(ValueError): newton(lambda x:x*x+1,lambda x:2*x,0)
        with self.assertRaises(ValueError): newton(lambda x:x,lambda x:1,1,tolerance=0)
        with self.assertRaises(RuntimeError): newton(lambda x:x*x-2,lambda x:2*x,1,max_iterations=1)


if __name__ == '__main__': unittest.main()
