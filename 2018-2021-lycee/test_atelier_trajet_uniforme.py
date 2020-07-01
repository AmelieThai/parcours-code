import unittest
from atelier_trajet_uniforme import distance

class AtelierTests(unittest.TestCase):

    def test_distance_reference(self):
        self.assertEqual(distance(12, 5), 60)
if __name__ == '__main__':
    unittest.main()
