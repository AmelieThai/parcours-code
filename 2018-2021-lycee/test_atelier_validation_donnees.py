import unittest
from atelier_validation_donnees import valider_note
from atelier_validation_donnees import nettoyer

class AtelierTests(unittest.TestCase):
    def test_note_reference(self):
        self.assertEqual(valider_note(12),12.0); self.assertEqual(valider_note(0),0); self.assertEqual(valider_note(20),20)
    def test_note_erreurs(self):
        for valeur in (-1,21,True,None,'12',float('nan')):
            with self.assertRaises(ValueError): valider_note(valeur)

    def test_nettoyer_reference(self):
        valeurs=[12,None,18,'9',-1]
        self.assertEqual(nettoyer(valeurs),{'valides':[12.0,18.0],'rejets':[(1,None),(3,'9'),(4,-1)]})
        self.assertEqual(valeurs,[12,None,18,'9',-1])
    def test_nettoyer_vide_et_conservation_effectif(self):
        self.assertEqual(nettoyer([]),{'valides':[],'rejets':[]})
        resultat=nettoyer(iter([0,20,True]))
        self.assertEqual(len(resultat['valides'])+len(resultat['rejets']),3)
        self.assertEqual(resultat['rejets'],[(2,True)])

if __name__ == "__main__": unittest.main()
