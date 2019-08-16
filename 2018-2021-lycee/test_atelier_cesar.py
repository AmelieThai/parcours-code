import unittest
from atelier_cesar import chiffrer
from atelier_cesar import candidats

class AtelierTests(unittest.TestCase):

    def test_chiffrer_reference(self):
        self.assertEqual(chiffrer('Az !', 3), 'Dc !')
        self.assertEqual(chiffrer('Été', 26), 'Été')

    def test_chiffrer_inverse_et_erreurs(self):
        self.assertEqual(chiffrer(chiffrer('Bonjour 12', 7), -7), 'Bonjour 12')
        with self.assertRaises(ValueError):
            chiffrer('abc', 1.5)

    def test_candidats_reference(self):
        essais = candidats('Erqmrxu')
        self.assertEqual(essais[3], 'Bonjour')
        self.assertEqual(len(essais), 26)
if __name__ == '__main__':
    unittest.main()
