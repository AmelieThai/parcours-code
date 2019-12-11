import unittest
from frequences_mots import frequences

class FrequencesTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(frequences('Chat, chat ! Chien.'), {'chat': 2, 'chien': 1})
    def test_accents_apostrophe_et_vide(self):
        self.assertEqual(frequences("École école l'école"), {'école': 2, "l'école": 1})
        self.assertEqual(frequences('123 _ !'), {})
        self.assertEqual(frequences(''), {})
    def test_contrat_et_somme(self):
        self.assertEqual(sum(frequences('Un deux un trois deux un').values()), 6)
        with self.assertRaises(ValueError): frequences(None)

if __name__ == '__main__': unittest.main()
