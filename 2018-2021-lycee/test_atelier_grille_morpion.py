import unittest
from atelier_grille_morpion import gagnant

class AtelierTests(unittest.TestCase):

    def test_gagnant_reference(self):
        self.assertEqual(gagnant([['X', 'X', 'X'], ['', '', ''], ['', '', '']]), 'X')
        self.assertEqual(gagnant([['O', '', ''], ['', 'O', ''], ['', '', 'O']]), 'O')
if __name__ == '__main__':
    unittest.main()
