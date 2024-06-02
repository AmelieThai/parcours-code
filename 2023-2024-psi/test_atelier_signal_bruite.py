import math
import random
import unittest
import atelier_signal_bruite as m


class AtelierTests(unittest.TestCase):
    def test_01_base_reproductible(self):
        avant=random.getstate()
        self.assertEqual(m.bruiter([1,2],0.5,7),m.bruiter([1,2],0.5,7))
        self.assertEqual(avant,random.getstate())

    def test_02_base_limites(self):
        self.assertEqual(m.bruiter([1,2],0),[1,2])
        with self.assertRaises(ValueError):
            m.bruiter([1],-1)

    def test_03_extension_reference(self):
        self.assertAlmostEqual(m.rapport_signal_bruit([1,1],[2,1]),10*math.log10(2))
        self.assertEqual(m.rapport_signal_bruit([1],[1]),math.inf)

    def test_04_extension_validation(self):
        self.assertEqual(m.rapport_signal_bruit([0],[1]),-math.inf)
        with self.assertRaises(ValueError):
            m.rapport_signal_bruit([1],[1,2])


if __name__ == "__main__":
    unittest.main()
