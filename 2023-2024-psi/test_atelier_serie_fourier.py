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


if __name__ == "__main__":
    unittest.main()
