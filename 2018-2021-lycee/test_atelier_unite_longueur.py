import unittest
from atelier_unite_longueur import en_metres

class AtelierTests(unittest.TestCase):

    def test_metres_reference(self):
        self.assertEqual(en_metres(250, 'cm'), 2.5)
        self.assertEqual(en_metres(3, 'km'), 3000)
if __name__ == '__main__':
    unittest.main()
