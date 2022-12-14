import math
import unittest
from derivee_numerique import derivee_centree


class DeriveeTests(unittest.TestCase):
    def test_references(self):
        self.assertAlmostEqual(derivee_centree(math.sin,0),1,places=8)
        self.assertAlmostEqual(derivee_centree(lambda x:x*x*x,2),12,places=7)

    def test_ordre_de_convergence(self):
        erreur1=abs(derivee_centree(math.sin,0,.1)-1)
        erreur2=abs(derivee_centree(math.sin,0,.05)-1)
        self.assertAlmostEqual(erreur1/erreur2,4,delta=.01)

    def test_arguments(self):
        for h in [0,-1,float('inf')]:
            with self.assertRaises(ValueError): derivee_centree(math.sin,0,h)
        with self.assertRaises(ValueError): derivee_centree(lambda x:float('nan'),0)


if __name__ == '__main__': unittest.main()
