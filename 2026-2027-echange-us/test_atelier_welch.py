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

    def test_03_extension_segments_identiques(self):
        attendu=m.periodogramme([1,-1,1,-1],4)
        obtenu=m.welch([1,-1]*6,4,4,2)
        for a,b in zip(attendu,obtenu):
            self.assertAlmostEqual(a,b)

    def test_04_extension_validation(self):
        with self.assertRaises(ValueError):
            m.welch([1,2],1,2,2)
        self.assertEqual(len(m.welch([1,2,3],1,2)),2)


if __name__ == "__main__":
    unittest.main()
