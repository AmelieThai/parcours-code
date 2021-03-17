import unittest
from simulation_marche import trajectoire


class MarcheTests(unittest.TestCase):
    def test_extremes_deterministes(self):
        self.assertEqual(trajectoire(4,1), [0,1,2,3,4])
        self.assertEqual(trajectoire(3,0), [0,-1,-2,-3])

    def test_invariants_et_reproductibilite(self):
        parcours=trajectoire(80,graine=10)
        self.assertEqual(parcours,trajectoire(80,graine=10))
        self.assertEqual(len(parcours),81)
        self.assertTrue(all(abs(b-a)==1 for a,b in zip(parcours,parcours[1:])))
        self.assertEqual(trajectoire(0),[0])

    def test_entrees_invalides(self):
        for n,p in [(-1,.5),(1.2,.5),(3,1.1),(3,float('nan'))]:
            with self.assertRaises(ValueError): trajectoire(n,p)


if __name__ == '__main__': unittest.main()
