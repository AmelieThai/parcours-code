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

    def test_03_extension_solution_analytique(self):
        _,q,i = m.simuler(1,0)[-1]
        self.assertAlmostEqual(q,math.cos(1),places=8)
        self.assertAlmostEqual(i,-math.sin(1),places=8)

    def test_04_extension_limites(self):
        self.assertEqual(m.simuler(2,3,nombre_pas=0),[(0,2,3)])
        with self.assertRaises(ValueError):
            m.simuler(1,0,pas=0)


if __name__ == "__main__":
    unittest.main()
