import math
import unittest
from euler_explicite import euler


class EulerTests(unittest.TestCase):
    def test_derivative_constante(self):
        points=euler(lambda t,y:2,0,1,3,4)
        self.assertEqual(len(points),5)
        self.assertEqual(points[-1],(1,5))
        self.assertEqual(euler(lambda t,y:2,1,0,5,4)[-1],(0,3))

    def test_convergence_et_intervalle_nul(self):
        erreur1=abs(euler(lambda t,y:y,0,1,1,50)[-1][1]-math.e)
        erreur2=abs(euler(lambda t,y:y,0,1,1,100)[-1][1]-math.e)
        self.assertLess(erreur2,erreur1)
        self.assertAlmostEqual(erreur1/erreur2,2,delta=.04)
        self.assertEqual(euler(lambda t,y:y,1,1,2,10),[(1,2)])

    def test_arguments(self):
        with self.assertRaises(ValueError): euler(lambda t,y:y,0,1,1,0)
        with self.assertRaises(ValueError): euler(lambda t,y:float('nan'),0,1,1,10)
        with self.assertRaises(ValueError): euler(lambda t,y:y,0,float('inf'),1,10)


if __name__ == '__main__': unittest.main()
