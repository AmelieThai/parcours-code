import unittest
from atelier_chute_libre import temps_chute

class AtelierTests(unittest.TestCase):

    def test_temps_reference(self):
        self.assertEqual(temps_chute(20, 10), 2)
if __name__ == '__main__':
    unittest.main()
