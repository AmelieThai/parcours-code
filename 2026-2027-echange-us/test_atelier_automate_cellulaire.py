import math
import random
import unittest
import atelier_automate_cellulaire as m


class AtelierTests(unittest.TestCase):
    def test_01_base_regles_extremes(self):
        self.assertEqual(m.pas(0,[1,0,1]),[0,0,0])
        self.assertEqual(m.pas(255,[1,0,1]),[1,1,1])

    def test_02_base_validation(self):
        with self.assertRaises(ValueError):
            m.pas(256,[0])

    def test_03_extension_regle_90(self):
        self.assertEqual(m.evoluer(90,[0,0,1,0,0],2),[[0,0,1,0,0],[0,1,0,1,0],[1,0,0,0,1]])

    def test_04_extension_zero_et_validation(self):
        self.assertEqual(m.evoluer(90,[1],0),[[1]])
        with self.assertRaises(ValueError):
            m.evoluer(90,[1],-1)


if __name__ == "__main__":
    unittest.main()
