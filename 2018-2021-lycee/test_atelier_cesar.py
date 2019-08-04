import unittest
from atelier_cesar import chiffrer

class AtelierTests(unittest.TestCase):

    def test_chiffrer_reference(self):
        self.assertEqual(chiffrer('Az !', 3), 'Dc !')
        self.assertEqual(chiffrer('Été', 26), 'Été')
if __name__ == '__main__':
    unittest.main()
