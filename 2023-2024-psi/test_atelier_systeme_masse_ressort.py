import math
import random
import unittest
import atelier_systeme_masse_ressort as m


class AtelierTests(unittest.TestCase):
    def test_01_base_reference(self):
        self.assertEqual(m.acceleration(2,3,2),-3)
        self.assertEqual(m.energie(2,1,3,2),7)

    def test_02_base_validation(self):
        with self.assertRaises(ValueError):
            m.acceleration(1,1,0)

    def test_03_extension_solution_et_energie(self):
        etats=m.simuler(1,0)
        self.assertAlmostEqual(etats[-1][1],math.cos(1),places=5)
        self.assertLess(max(abs(m.energie(x,v)-0.5) for _,x,v in etats),2e-5)

    def test_04_extension_stabilite(self):
        self.assertEqual(m.simuler(2,3,nombre_pas=0),[(0,2,3)])
        with self.assertRaises(ValueError):
            m.simuler(1,0,pas=2)


if __name__ == "__main__":
    unittest.main()
