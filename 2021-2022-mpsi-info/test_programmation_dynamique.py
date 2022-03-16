import unittest
from programmation_dynamique import minimum_pieces


class DynamiqueTests(unittest.TestCase):
    def test_cas_non_glouton(self):
        self.assertEqual(minimum_pieces([1,3,4],6),2)
        self.assertEqual(minimum_pieces([2,5],14),4)

    def test_impossible_et_zero(self):
        self.assertIsNone(minimum_pieces([2,4],3))
        self.assertIsNone(minimum_pieces([],1))
        self.assertEqual(minimum_pieces([],0),0)

    def test_arguments(self):
        for pieces,somme in [([0,1],4),([1.5],3),([1],-1),([1],True)]:
            with self.assertRaises(ValueError): minimum_pieces(pieces,somme)


if __name__ == '__main__': unittest.main()
