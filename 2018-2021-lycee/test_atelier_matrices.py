import unittest
from atelier_matrices import transposee


class AtelierTests(unittest.TestCase):
    def test_transposee_reference(self): self.assertEqual(transposee([[1,2,3],[4,5,6]]),[[1,4],[2,5],[3,6]])
    def test_transposee_bords_et_erreurs(self):
        self.assertEqual(transposee([]),[])
        with self.assertRaises(ValueError): transposee([[1],[2,3]])
        with self.assertRaises(ValueError): transposee([[float('nan')]])

if __name__ == "__main__": unittest.main()
