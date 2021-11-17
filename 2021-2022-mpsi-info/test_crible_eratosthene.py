import unittest
from crible_eratosthene import premiers_jusqua


class CribleTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(premiers_jusqua(30),[2,3,5,7,11,13,17,19,23,29])

    def test_petites_bornes(self):
        self.assertEqual(premiers_jusqua(0),[])
        self.assertEqual(premiers_jusqua(1),[])
        self.assertEqual(premiers_jusqua(2),[2])
        self.assertNotIn(49,premiers_jusqua(49))

    def test_arguments(self):
        for n in [-1,3.5,True]:
            with self.assertRaises(ValueError): premiers_jusqua(n)


if __name__ == '__main__': unittest.main()
