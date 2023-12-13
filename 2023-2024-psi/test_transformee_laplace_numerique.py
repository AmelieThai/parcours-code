import math
import unittest
from transformee_laplace_numerique import laplace_finie


class LaplaceTests(unittest.TestCase):
    def test_constante_avec_troncature(self):
        s,T=2,3
        attendu=(1-math.exp(-s*T))/s
        self.assertAlmostEqual(laplace_finie(lambda t:1,s,T,10000),attendu,delta=2e-8)

    def test_signal_lineaire_et_s_nul(self):
        s,T=2,3
        attendu=(1-math.exp(-s*T)*(1+s*T))/(s*s)
        self.assertAlmostEqual(laplace_finie(lambda t:t,s,T,10000),attendu,delta=2e-8)
        self.assertAlmostEqual(laplace_finie(lambda t:3,0,2),6)

    def test_arguments(self):
        for s,T,n in [(-1,2,10),(1,0,10),(1,2,0),(1,2,1.5)]:
            with self.assertRaises(ValueError): laplace_finie(lambda t:1,s,T,n)
        with self.assertRaises(ValueError): laplace_finie(lambda t:float('nan'),1,2)


if __name__ == '__main__': unittest.main()
