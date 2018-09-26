import unittest
from durees import decomposer, recomposer

class DureesTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(decomposer(3661), (1, 1, 1))
    def test_zero_et_grande_duree(self):
        self.assertEqual(decomposer(0), (0, 0, 0))
        self.assertEqual(decomposer(90061), (25, 1, 1))
        for n in (0, 59, 60, 3599, 86400, 987654):
            self.assertEqual(recomposer(*decomposer(n)), n)
    def test_erreurs(self):
        for n in (-1, 2.5, True):
            with self.assertRaises(ValueError): decomposer(n)
        with self.assertRaises(ValueError): recomposer(1, 60, 0)
        with self.assertRaises(ValueError): recomposer(1, 0, -1)

if __name__ == '__main__': unittest.main()
