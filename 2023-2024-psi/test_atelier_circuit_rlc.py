import math
import random
import unittest
import atelier_circuit_rlc as m


class AtelierTests(unittest.TestCase):
    def test_01_base_reference(self):
        self.assertEqual(m.derivee(2,3,1,2,1,0),(3,-2.5))
        self.assertEqual(m.energie(2,3,2,1),11)

    def test_02_base_validation(self):
        with self.assertRaises(ValueError):
            m.derivee(1,0,inductance=0)


if __name__ == "__main__":
    unittest.main()
