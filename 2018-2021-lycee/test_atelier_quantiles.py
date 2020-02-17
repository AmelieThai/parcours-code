import unittest
from atelier_quantiles import mediane

class AtelierTests(unittest.TestCase):

    def test_mediane_reference(self):
        self.assertEqual(mediane([9, 1, 3, 5]), 4)
        self.assertEqual(mediane([1, 9, 3]), 3)
if __name__ == '__main__':
    unittest.main()
