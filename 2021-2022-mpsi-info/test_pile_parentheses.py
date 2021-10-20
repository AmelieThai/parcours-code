import unittest
from pile_parentheses import bien_parenthese


class PileTests(unittest.TestCase):
    def test_imbrication(self):
        self.assertTrue(bien_parenthese('f({a:[1,2]})'))

    def test_limites_et_desaccords(self):
        self.assertTrue(bien_parenthese(''))
        for texte in ['([)]',')(', '[',']']:
            self.assertFalse(bien_parenthese(texte))

    def test_type(self):
        with self.assertRaises(TypeError): bien_parenthese(None)


if __name__ == '__main__': unittest.main()
