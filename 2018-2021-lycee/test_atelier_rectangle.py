import unittest
from atelier_rectangle import aire
from atelier_rectangle import diagonale

class AtelierTests(unittest.TestCase):
    def test_aire_reference(self): self.assertEqual(aire(3,4),12)
    def test_aire_bords(self):
        self.assertEqual(aire(0,4),0)
        for a,b in [(-1,2),(2,float('inf'))]:
            with self.assertRaises(ValueError): aire(a,b)

    def test_diagonale_reference(self): self.assertEqual(diagonale(3,4),5)
    def test_diagonale_symetrie_et_erreur(self):
        self.assertEqual(diagonale(0,4),4)
        self.assertEqual(diagonale(5,12),diagonale(12,5))
        with self.assertRaises(ValueError): diagonale(2,-1)

if __name__ == "__main__": unittest.main()
