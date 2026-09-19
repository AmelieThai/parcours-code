import math
import random
import unittest
import atelier_welch as m


class AtelierTests(unittest.TestCase):
    def test_01_base_impulsion(self):
        for valeur in m.periodogramme([1,0,0,0],2):
            self.assertAlmostEqual(valeur,0.125)

    def test_02_base_parseval_validation(self):
        self.assertAlmostEqual(sum(m.periodogramme([1,-2,3],2))*2/3,14/3)
        with self.assertRaises(ValueError):
            m.periodogramme([],1)


if __name__ == "__main__":
    unittest.main()
