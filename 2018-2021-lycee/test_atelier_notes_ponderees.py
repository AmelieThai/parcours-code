import unittest
from atelier_notes_ponderees import moyenne

class AtelierTests(unittest.TestCase):

    def test_moyenne_reference(self):
        self.assertEqual(moyenne([10, 16], [1, 2]), 14)
if __name__ == '__main__':
    unittest.main()
