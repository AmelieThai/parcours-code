import unittest
from suites_geometriques import suite

class GeometriquesTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(suite(3, 2, 4), [3, 6, 12, 24])
    def test_zero_et_raisons_particulieres(self):
        self.assertEqual(suite(3, 2, 0), [])
        self.assertEqual(suite(3, 0, 4), [3, 0, 0, 0])
        self.assertEqual(suite(2, -1, 4), [2, -2, 2, -2])
        self.assertEqual(suite(8, 0.5, 4), [8, 4, 2, 1])
    def test_erreurs(self):
        for args in ((2, 3, -1), (2, 3, True), (float('inf'), 2, 2), (2, '3', 2)):
            with self.assertRaises(ValueError): suite(*args)

if __name__ == '__main__': unittest.main()
