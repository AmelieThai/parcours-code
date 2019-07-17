import unittest
from atelier_anagrammes import signature
from atelier_anagrammes import groupes

class AtelierTests(unittest.TestCase):
    def test_signature_reference(self):
        self.assertEqual(signature('Écouter !'),signature('coûteRÉ'))
        self.assertEqual(signature('Ab ba 123'),'aabb')
    def test_signature_vide_et_erreur(self):
        self.assertEqual(signature('123 !'),'')
        with self.assertRaises(ValueError): signature(None)

    def test_groupes_reference(self):
        self.assertEqual(groupes(['gare','chien','rage','niche','seul']),[['gare','rage'],['chien','niche']])
    def test_groupes_bords_et_erreur(self):
        self.assertEqual(groupes([]),[]); self.assertEqual(groupes(['un']),[])
        with self.assertRaises(ValueError): groupes(['abc',12])

if __name__ == "__main__": unittest.main()
