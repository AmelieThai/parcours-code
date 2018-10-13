import unittest
from atelier_triangle import perimetre
from atelier_triangle import aire

class AtelierTests(unittest.TestCase):
    def test_perimetre_reference(self): self.assertEqual(perimetre(3,4,5),12)
    def test_triangle_invalide(self):
        for abc in [(1,2,3),(0,2,2),(-1,2,2),(float('nan'),2,2)]:
            with self.assertRaises(ValueError): perimetre(*abc)

    def test_aire_reference(self): self.assertEqual(aire(3,4,5),6)
    def test_aire_permutation_et_erreur(self):
        self.assertAlmostEqual(aire(5,3,4),aire(3,4,5))
        self.assertAlmostEqual(aire(2,2,2),3**0.5)
        with self.assertRaises(ValueError): aire(1,1,2)

if __name__ == "__main__": unittest.main()
