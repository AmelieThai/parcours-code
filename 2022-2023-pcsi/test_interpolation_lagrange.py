import unittest
from interpolation_lagrange import interpoler


class InterpolationTests(unittest.TestCase):
    def test_polynome_connu(self):
        self.assertAlmostEqual(interpoler([0,1,2],[0,1,4],1.5),2.25)

    def test_noeuds_et_point_unique(self):
        for x,y in zip([0,1,2],[3,5,8]): self.assertAlmostEqual(interpoler([0,1,2],[3,5,8],x),y)
        self.assertEqual(interpoler([2],[7],100),7)

    def test_entrees_invalides(self):
        for xs,ys in [([],[]),([0,0],[1,2]),([0,1],[1]),([0,float('nan')],[1,2])]:
            with self.assertRaises(ValueError): interpoler(xs,ys,1)


if __name__ == '__main__': unittest.main()
