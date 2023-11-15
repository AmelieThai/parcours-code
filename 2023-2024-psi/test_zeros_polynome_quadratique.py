import unittest
from zeros_polynome_quadratique import racines


class RacinesTests(unittest.TestCase):
    def test_reelles_et_doubles(self):
        self.assertEqual(sorted(racines(1,-5,6)),[2,3])
        self.assertEqual(racines(1,-2,1),(1,1))
        self.assertEqual(racines(2,0,0),(0,0))

    def test_complexes_et_petite_racine(self):
        zs=racines(1,0,1)
        for z in zs: self.assertAlmostEqual(abs(z*z+1),0)
        petit=min(racines(1,1e8,1),key=abs)
        self.assertAlmostEqual(petit,-1e-8,places=15)
        self.assertAlmostEqual(petit*petit+1e8*petit+1,0,places=12)

    def test_arguments(self):
        for coeffs in [(0,1,2),(1,float('nan'),1),(1,1e308,1)]:
            with self.assertRaises(ValueError): racines(*coeffs)


if __name__ == '__main__': unittest.main()
