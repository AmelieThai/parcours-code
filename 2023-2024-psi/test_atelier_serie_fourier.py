import math
import random
import unittest
import atelier_serie_fourier as m


class AtelierTests(unittest.TestCase):
    def test_01_base_reference(self):
        self.assertAlmostEqual(m.coefficient_cos([3]*8,0),3)
        signal=[2*math.cos(2*math.pi*n/16) for n in range(16)]
        self.assertAlmostEqual(m.coefficient_cos(signal,1),2)

    def test_02_base_validation(self):
        with self.assertRaises(ValueError):
            m.coefficient_cos([],0)

    def test_03_extension_reference(self):
        self.assertAlmostEqual(m.carre(math.pi/2,1),4/math.pi)
        self.assertAlmostEqual(m.carre(-math.pi/2,3),-m.carre(math.pi/2,3))

    def test_04_extension_limites(self):
        self.assertEqual(m.carre(0,20),0)
        with self.assertRaises(ValueError):
            m.carre(1,0)


if __name__ == "__main__":
    unittest.main()
