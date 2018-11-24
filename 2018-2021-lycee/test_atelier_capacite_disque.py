import unittest
from atelier_capacite_disque import fichiers_possibles

class AtelierTests(unittest.TestCase):

    def test_identiques_reference(self):
        self.assertEqual(fichiers_possibles(1000, 300), 3)
if __name__ == '__main__':
    unittest.main()
