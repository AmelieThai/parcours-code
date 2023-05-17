import unittest
from ressort_equilibre import longueurs_equilibre


class RessortTests(unittest.TestCase):
    def test_loi_hooke(self):
        ks,ls,force=[100,200],[1,1],10
        resultat=longueurs_equilibre(ks,ls,force)
        for k,l,longueur in zip(ks,ls,resultat): self.assertAlmostEqual(k*(longueur-l),force)
        self.assertAlmostEqual(sum(resultat),2.15)

    def test_force_nulle_et_compression(self):
        self.assertEqual(longueurs_equilibre([100],[1],0),[1])
        self.assertEqual(longueurs_equilibre([100],[1],-50),[.5])

    def test_arguments_et_domaine(self):
        for ks,ls,f in [([],[],1),([0],[1],1),([1],[1,2],1),([100],[1],-101),([1],[float('nan')],1)]:
            with self.assertRaises(ValueError): longueurs_equilibre(ks,ls,f)


if __name__ == '__main__': unittest.main()
