import math
import random
import unittest
import atelier_lsysteme as m

class AtelierTests(unittest.TestCase):

    def test_01_base_reecriture(self):
        self.assertEqual(m.reecrire('F', {'F': 'F+F'}, 2), 'F+F+F+F')
        self.assertEqual(m.reecrire('X', {}, 2), 'X')
if __name__ == '__main__':
    unittest.main()
