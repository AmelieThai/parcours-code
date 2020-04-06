import unittest
from atelier_echantillons_stratifies import quotas
from atelier_echantillons_stratifies import echantillonner

class AtelierTests(unittest.TestCase):
    def test_quotas_reference(self):
        self.assertEqual(quotas({'A':6,'B':4},5),{'A':3,'B':2})
        self.assertEqual(quotas({'A':1,'B':1,'C':1},2),{'A':1,'B':1,'C':0})
    def test_quotas_bords_et_erreurs(self):
        self.assertEqual(quotas({},0),{}); self.assertEqual(quotas({'A':0},0),{'A':0})
        with self.assertRaises(ValueError): quotas({'A':2},3)
        with self.assertRaises(ValueError): quotas({'A':-1},0)

    def test_tirage_tailles_et_reproductibilite(self):
        g={'A':list(range(6)),'B':list(range(10,14))}
        a=echantillonner(g,5,42)
        self.assertEqual(a,echantillonner(g,5,42)); self.assertEqual({k:len(v) for k,v in a.items()},{'A':3,'B':2})
        for k,v in a.items(): self.assertTrue(set(v)<=set(g[k]))
    def test_tirage_global_et_erreurs(self):
        import random
        avant=random.getstate(); self.assertEqual(echantillonner({'A':[]},0),{'A':[]})
        self.assertEqual(random.getstate(),avant)
        with self.assertRaises(ValueError): echantillonner({'A':[1]},2)

if __name__ == "__main__": unittest.main()
