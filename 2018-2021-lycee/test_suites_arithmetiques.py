import unittest
from suites_arithmetiques import suite

class ArithmetiquesTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(suite(2, 3, 4), [2, 5, 8, 11])
    def test_zero_et_raison_negative(self):
        self.assertEqual(suite(3, 1, 0), [])
        self.assertEqual(suite(3, -0.5, 3), [3, 2.5, 2])
        valeurs = suite(-2, 7, 20)
        self.assertTrue(all(b-a == 7 for a,b in zip(valeurs, valeurs[1:])))
    def test_contrats(self):
        for args in ((2, 3, -1), (2, 3, 2.5), (2, float('nan'), 3), (True, 3, 2)):
            with self.assertRaises(ValueError): suite(*args)

if __name__ == '__main__': unittest.main()
