import unittest
from atelier_trajet_uniforme import distance
from atelier_trajet_uniforme import rencontre

class AtelierTests(unittest.TestCase):
    def test_distance_reference(self): self.assertEqual(distance(12,5),60)
    def test_distance_bords_et_erreurs(self):
        self.assertEqual(distance(0,100),0)
        for args in [(-1,2),(1,float('nan')),(True,2)]:
            with self.assertRaises(ValueError): distance(*args)

    def test_rencontre_reference(self):
        self.assertEqual(rencontre(3,2,100),(20,60))
        self.assertEqual(rencontre(0,2,10),(5,0))
    def test_rencontre_limites(self):
        self.assertEqual(rencontre(0,0,0),(0,0))
        with self.assertRaises(ValueError): rencontre(0,0,10)
        with self.assertRaises(ValueError): rencontre(-1,2,10)

if __name__ == "__main__": unittest.main()
