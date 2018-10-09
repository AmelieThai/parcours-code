import unittest
from atelier_triangle import perimetre

class AtelierTests(unittest.TestCase):

    def test_perimetre_reference(self):
        self.assertEqual(perimetre(3, 4, 5), 12)
if __name__ == '__main__':
    unittest.main()
