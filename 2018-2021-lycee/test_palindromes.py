import unittest
from palindromes import est_palindrome

class PalindromesTests(unittest.TestCase):
    def test_reference(self):
        self.assertTrue(est_palindrome('Ésope reste ici et se repose'))
        self.assertFalse(est_palindrome('Bonjour'))
    def test_normalisation_et_bords(self):
        for texte in ('', '!', 'Été !', 'A', '12 21', 'été'):
            self.assertTrue(est_palindrome(texte))
        self.assertFalse(est_palindrome('123'))
    def test_entree_invalide(self):
        for texte in (None, 121, ['a']):
            with self.assertRaises(ValueError): est_palindrome(texte)

if __name__ == '__main__': unittest.main()
