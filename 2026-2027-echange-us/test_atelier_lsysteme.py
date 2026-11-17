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


if __name__ == "__main__":
    unittest.main()
