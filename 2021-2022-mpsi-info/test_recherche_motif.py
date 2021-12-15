import unittest
from recherche_motif import occurrences


class MotifTests(unittest.TestCase):
    def test_occurrences(self):
        self.assertEqual(occurrences('abracadabra','abra'),[0,7])
        self.assertEqual(occurrences('aaaa','aa'),[0,1,2])

    def test_absence_et_limites(self):
        self.assertEqual(occurrences('','a'),[])
        self.assertEqual(occurrences('ab','abc'),[])
        self.assertEqual(occurrences('été','é'),[0,2])

    def test_arguments(self):
        with self.assertRaises(ValueError): occurrences('abc','')
        with self.assertRaises(TypeError): occurrences(123,'1')


if __name__ == '__main__': unittest.main()
