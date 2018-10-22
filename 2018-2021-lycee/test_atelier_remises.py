import unittest
from atelier_remises import appliquer
from atelier_remises import successives

class AtelierTests(unittest.TestCase):
    def test_remise_reference(self):
        self.assertEqual(appliquer(1000,20),800)
        self.assertEqual(appliquer(101,50),51)
    def test_remise_bords_et_contrats(self):
        self.assertEqual(appliquer(100,100),0)
        self.assertEqual(appliquer(100,0),100)
        for args in [(-1,2),(100,101),(1,2.5)]:
            with self.assertRaises(ValueError): appliquer(*args)

    def test_successives_reference(self):
        self.assertEqual(successives(10000,[20,10]),7200)
        self.assertNotEqual(successives(10000,[20,10]),appliquer(10000,30))
    def test_successives_vide_et_erreur(self):
        self.assertEqual(successives(123,[]),123)
        with self.assertRaises(ValueError): successives(100,[10,-1])

if __name__ == "__main__": unittest.main()
