import unittest
from atelier_collatz import etape
from atelier_collatz import trajectoire

class AtelierTests(unittest.TestCase):
    def test_etape_reference(self):
        self.assertEqual(etape(7),22); self.assertEqual(etape(8),4)
    def test_etape_contrats(self):
        for n in (0,-1,True,2.5):
            with self.assertRaises(ValueError): etape(n)

    def test_trajectoire_reference(self):
        self.assertEqual(trajectoire(6),[6,3,10,5,16,8,4,2,1])
        self.assertEqual(trajectoire(2,1),[2,1])
    def test_trajectoire_limites(self):
        self.assertEqual(trajectoire(1,0),[1])
        with self.assertRaises(RuntimeError): trajectoire(7,1)
        with self.assertRaises(ValueError): trajectoire(2,-1)

if __name__ == "__main__": unittest.main()
