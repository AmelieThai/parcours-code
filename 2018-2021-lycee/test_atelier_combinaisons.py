import unittest
from atelier_combinaisons import factorielle

class AtelierTests(unittest.TestCase):

    def test_factorielle_reference(self):
        self.assertEqual(factorielle(5), 120)
        self.assertEqual(factorielle(0), 1)
if __name__ == '__main__':
    unittest.main()
