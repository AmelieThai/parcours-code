import unittest
from atelier_capacite_disque import fichiers_possibles


class AtelierTests(unittest.TestCase):
    def test_identiques_reference(self): self.assertEqual(fichiers_possibles(1000,300),3)
    def test_identiques_bords(self):
        self.assertEqual(fichiers_possibles(0,3),0)
        for args in [(-1,3),(1,0),(1,True)]:
            with self.assertRaises(ValueError): fichiers_possibles(*args)

if __name__ == "__main__": unittest.main()
