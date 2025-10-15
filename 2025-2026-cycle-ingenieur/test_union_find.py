import unittest
from union_find import EnsemblesDisjoints


class UnionFindTests(unittest.TestCase):
    def test_connexite_et_comptage(self):
        groupes = EnsemblesDisjoints(5)
        groupes.unir(0, 1)
        groupes.unir(1, 2)
        self.assertEqual(groupes.trouver(0), groupes.trouver(2))
        self.assertNotEqual(groupes.trouver(0), groupes.trouver(4))
        self.assertEqual(groupes.composantes, 3)

    def test_idempotence_et_vide(self):
        groupes = EnsemblesDisjoints(2)
        self.assertTrue(groupes.unir(0, 1))
        self.assertFalse(groupes.unir(1, 0))
        self.assertEqual(groupes.composantes, 1)
        self.assertEqual(EnsemblesDisjoints(0).composantes, 0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            EnsemblesDisjoints(-1)
        for indice in (-1, 2, True, 0.5):
            with self.assertRaises(ValueError):
                EnsemblesDisjoints(2).trouver(indice)


if __name__ == "__main__":
    unittest.main()
