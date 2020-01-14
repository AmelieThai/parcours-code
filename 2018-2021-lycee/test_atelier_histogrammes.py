import unittest
from atelier_histogrammes import compter

class AtelierTests(unittest.TestCase):

    def test_comptage_reference(self):
        self.assertEqual(compter([0, 1, 2, 3], [0, 2, 4]), [2, 2])
        self.assertEqual(compter([0, 2, 4], [0, 2, 4]), [1, 2])
if __name__ == '__main__':
    unittest.main()
