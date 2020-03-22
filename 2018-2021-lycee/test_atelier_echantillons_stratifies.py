import unittest
from atelier_echantillons_stratifies import quotas

class AtelierTests(unittest.TestCase):

    def test_quotas_reference(self):
        self.assertEqual(quotas({'A': 6, 'B': 4}, 5), {'A': 3, 'B': 2})
        self.assertEqual(quotas({'A': 1, 'B': 1, 'C': 1}, 2), {'A': 1, 'B': 1, 'C': 0})
if __name__ == '__main__':
    unittest.main()
