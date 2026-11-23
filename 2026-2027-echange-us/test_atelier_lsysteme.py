import math
import random
import unittest
import atelier_lsysteme as m


class AtelierTests(unittest.TestCase):
    def test_01_base_reecriture(self):
        self.assertEqual(m.reecrire('F',{'F':'F+F'},2),'F+F+F+F')
        self.assertEqual(m.reecrire('X',{},2),'X')

    def test_02_base_limites(self):
        with self.assertRaises(ValueError):
            m.reecrire('F',{'F':'FF'},5,max_longueur=10)

    def test_03_extension_carre_et_branche(self):
        segments=m.tortue('F+F+F+F')
        self.assertEqual(len(segments),4)
        self.assertAlmostEqual(segments[-1][1][0],0)
        self.assertAlmostEqual(segments[-1][1][1],0)
        self.assertEqual(len(m.tortue('F[+F]F')),3)

    def test_04_extension_validation(self):
        for mot in ('F]','F['):
            with self.assertRaises(ValueError):
                m.tortue(mot)


if __name__ == "__main__":
    unittest.main()
