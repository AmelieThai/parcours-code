import unittest
from arbres_binaires import inserer,parcours_infixe


class ArbreTests(unittest.TestCase):
    def test_ordre_et_doublons(self):
        arbre=None
        for cle in [4,2,5,1,3,2]: arbre=inserer(arbre,cle)
        self.assertEqual(parcours_infixe(arbre),[1,2,3,4,5])

    def test_vide_et_arbre_degenere(self):
        self.assertEqual(parcours_infixe(None),[])
        arbre=None
        for cle in range(1500): arbre=inserer(arbre,cle)
        self.assertEqual(parcours_infixe(arbre),list(range(1500)))

    def test_cle_invalide_sans_mutation(self):
        arbre=inserer(None,2)
        for valeur in ['a',float('nan'),True]:
            with self.assertRaises(ValueError): inserer(arbre,valeur)
        self.assertEqual(parcours_infixe(arbre),[2])


if __name__ == '__main__': unittest.main()
