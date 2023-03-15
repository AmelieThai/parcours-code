import math
import unittest
from integration_simpson import simpson


class SimpsonTests(unittest.TestCase):
    def test_exactitude_polynome(self):
        self.assertAlmostEqual(simpson(lambda x:x*x*x,0,1,10),.25)
        self.assertAlmostEqual(simpson(lambda x:x*x*x,1,0,10),-.25)

    def test_fonction_lisse_et_borne_egale(self):
        self.assertAlmostEqual(simpson(math.sin,0,math.pi,100),2,places=7)
        self.assertEqual(simpson(math.sin,1,1),0)

    def test_arguments(self):
        for n in [0,3,-2,True,2.2]:
            with self.assertRaises(ValueError): simpson(math.sin,0,1,n)
        with self.assertRaises(ValueError): simpson(lambda x:float('inf'),0,1)


if __name__ == '__main__': unittest.main()
