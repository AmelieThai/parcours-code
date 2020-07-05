import unittest
from atelier_trajet_uniforme import distance


class AtelierTests(unittest.TestCase):
    def test_distance_reference(self): self.assertEqual(distance(12,5),60)
    def test_distance_bords_et_erreurs(self):
        self.assertEqual(distance(0,100),0)
        for args in [(-1,2),(1,float('nan')),(True,2)]:
            with self.assertRaises(ValueError): distance(*args)

if __name__ == "__main__": unittest.main()
