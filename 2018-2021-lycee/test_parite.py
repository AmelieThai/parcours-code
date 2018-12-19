import unittest
from parite import classer

class PariteTests(unittest.TestCase):
    def test_reference(self): self.assertEqual(classer([3, 0, -2]), {'pairs': [0, -2], 'impairs': [3]})
    def test_vide_ordre_et_non_mutation(self):
        self.assertEqual(classer([]), {'pairs': [], 'impairs': []})
        valeurs = [4, 2, 3, 1]
        self.assertEqual(classer(iter(valeurs)), {'pairs': [4, 2], 'impairs': [3, 1]})
        self.assertEqual(valeurs, [4, 2, 3, 1])
    def test_entrees_invalides(self):
        for valeurs in ([2.5], [True], ['3']):
            with self.assertRaises(ValueError): classer(valeurs)

if __name__ == '__main__': unittest.main()
