import unittest
from atelier_compressions_rle import encoder
from atelier_compressions_rle import decoder

class AtelierTests(unittest.TestCase):

    def test_encoder_reference(self):
        self.assertEqual(encoder('aaabb'), [('a', 3), ('b', 2)])

    def test_encoder_bords_et_erreur(self):
        self.assertEqual(encoder(''), [])
        self.assertEqual(encoder('aba'), [('a', 1), ('b', 1), ('a', 1)])
        with self.assertRaises(ValueError):
            encoder(12)

    def test_decoder_reference_et_inverse(self):
        self.assertEqual(decoder([('a', 3), ('b', 2)]), 'aaabb')
        for texte in ('', 'abc', 'ééé!!', 'aaaaab'):
            self.assertEqual(decoder(encoder(texte)), texte)
if __name__ == '__main__':
    unittest.main()
