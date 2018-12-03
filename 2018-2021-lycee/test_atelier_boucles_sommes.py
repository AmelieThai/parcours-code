import unittest
from atelier_boucles_sommes import somme_carres

class AtelierTests(unittest.TestCase):

    def test_carres_reference(self):
        self.assertEqual(somme_carres(3), 14)
        for n in range(20):
            self.assertEqual(somme_carres(n), n * (n + 1) * (2 * n + 1) // 6)
if __name__ == '__main__':
    unittest.main()
