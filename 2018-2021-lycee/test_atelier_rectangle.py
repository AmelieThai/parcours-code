import unittest
from atelier_rectangle import aire

class AtelierTests(unittest.TestCase):

    def test_aire_reference(self):
        self.assertEqual(aire(3, 4), 12)
if __name__ == '__main__':
    unittest.main()
