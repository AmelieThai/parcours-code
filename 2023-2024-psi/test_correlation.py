import unittest
from correlation import pearson


class CorrelationTests(unittest.TestCase):
    def test_references(self):
        self.assertAlmostEqual(pearson([1,2,3],[2,4,6]),1)
        self.assertAlmostEqual(pearson([1,2,3],[6,4,2]),-1)
        self.assertAlmostEqual(pearson([-1,0,1],[1,-2,1]),0)

    def test_invariance_decalage_et_echelle(self):
        x,y=[1,2,4,8],[3,1,9,4]
        self.assertAlmostEqual(pearson(x,y),pearson([2*v+5 for v in x],[3*v-1 for v in y]))

    def test_arguments(self):
        for x,y in [([],[]),([1,2],[1]),([1,1],[1,2]),([1,float('nan')],[1,2])]:
            with self.assertRaises(ValueError): pearson(x,y)


if __name__ == '__main__': unittest.main()
