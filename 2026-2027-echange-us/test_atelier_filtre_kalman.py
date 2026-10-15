import math
import random
import unittest
import atelier_filtre_kalman as m


class AtelierTests(unittest.TestCase):
    def test_01_base_reference(self):
        self.assertEqual(m.corriger(0,1,2,1),(1,0.5))
        self.assertEqual(m.corriger(3,0,9,1),(3,0))

    def test_02_base_variances_invalides(self):
        with self.assertRaises(ValueError):
            m.corriger(0,1,2,0)

    def test_03_extension_suite(self):
        resultat=m.filtrer([1,1],0,1)
        self.assertAlmostEqual(resultat[0][0],0.5)
        self.assertAlmostEqual(resultat[1][0],2/3)
        self.assertAlmostEqual(resultat[1][1],1/3)

    def test_04_extension_absence_et_validation(self):
        self.assertEqual(m.filtrer([None],0.5,1),[(0,1.5)])
        with self.assertRaises(ValueError):
            m.filtrer([1],-1)


if __name__ == "__main__":
    unittest.main()
