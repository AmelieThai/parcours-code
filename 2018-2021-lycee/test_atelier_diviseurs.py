import unittest
from atelier_diviseurs import diviseurs

class AtelierTests(unittest.TestCase):

    def test_diviseurs_reference(self):
        self.assertEqual(diviseurs(12), [1, 2, 3, 4, 6, 12])
if __name__ == '__main__':
    unittest.main()
