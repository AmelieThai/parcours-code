import unittest
from atelier_diviseurs import diviseurs


class AtelierTests(unittest.TestCase):
    def test_diviseurs_reference(self): self.assertEqual(diviseurs(12),[1,2,3,4,6,12])
    def test_diviseurs_carres_et_erreurs(self):
        self.assertEqual(diviseurs(1),[1]); self.assertEqual(diviseurs(9),[1,3,9])
        for n in (0,-1,True):
            with self.assertRaises(ValueError): diviseurs(n)

if __name__ == "__main__": unittest.main()
