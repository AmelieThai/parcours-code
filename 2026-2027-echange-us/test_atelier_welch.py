import math
import random
import unittest
import atelier_welch as m

class AtelierTests(unittest.TestCase):

    def test_01_base_impulsion(self):
        for valeur in m.periodogramme([1, 0, 0, 0], 2):
            self.assertAlmostEqual(valeur, 0.125)
if __name__ == '__main__':
    unittest.main()
