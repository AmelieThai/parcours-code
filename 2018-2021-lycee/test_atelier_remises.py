import unittest
from atelier_remises import appliquer

class AtelierTests(unittest.TestCase):

    def test_remise_reference(self):
        self.assertEqual(appliquer(1000, 20), 800)
        self.assertEqual(appliquer(101, 50), 51)
if __name__ == '__main__':
    unittest.main()
