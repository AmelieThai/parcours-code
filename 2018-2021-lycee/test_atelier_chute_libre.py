import unittest
from atelier_chute_libre import temps_chute
from atelier_chute_libre import trajectoire

class AtelierTests(unittest.TestCase):
    def test_temps_reference(self): self.assertEqual(temps_chute(20,10),2)
    def test_temps_zero_et_erreurs(self):
        self.assertEqual(temps_chute(0),0)
        for args in [(-1,10),(1,0),(float('nan'),10)]:
            with self.assertRaises(ValueError): temps_chute(*args)

    def test_trajectoire_reference(self):
        self.assertEqual(trajectoire(20,1,10),[(0,20,0),(1,15,10),(2,0,20)])
        points=trajectoire(20,0.7,10)
        self.assertEqual(points[-1],(2,0,20)); self.assertTrue(all(h>=0 for _,h,_ in points))
    def test_trajectoire_limites(self):
        self.assertEqual(trajectoire(0,1),[(0,0,0)])
        with self.assertRaises(ValueError): trajectoire(20,0,10)
        with self.assertRaises(ValueError): trajectoire(20,1e-20,10)

if __name__ == "__main__": unittest.main()
