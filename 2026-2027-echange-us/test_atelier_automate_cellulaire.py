import math
import random
import unittest
import atelier_automate_cellulaire as m

class AtelierTests(unittest.TestCase):

    def test_01_base_regles_extremes(self):
        self.assertEqual(m.pas(0, [1, 0, 1]), [0, 0, 0])
        self.assertEqual(m.pas(255, [1, 0, 1]), [1, 1, 1])
if __name__ == '__main__':
    unittest.main()
