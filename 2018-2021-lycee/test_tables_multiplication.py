import unittest
from tables_multiplication import table

class TablesTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(table(3, 1, 2), [(3, 1, 3), (3, 2, 6)])
    def test_bornes_zero_et_negatifs(self):
        self.assertEqual(table(0, 0, 0), [(0, 0, 0)])
        self.assertEqual(table(-3, -2, -1), [(-3, -2, 6), (-3, -1, 3)])
        self.assertEqual(len(table(7)), 10)
    def test_erreurs(self):
        with self.assertRaises(ValueError): table(2, 4, 1)
        with self.assertRaises(ValueError): table(2.5)
        with self.assertRaises(ValueError): table(True)

if __name__ == '__main__': unittest.main()
