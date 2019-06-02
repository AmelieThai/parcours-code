import unittest
from atelier_collatz import etape


class AtelierTests(unittest.TestCase):
    def test_etape_reference(self):
        self.assertEqual(etape(7),22); self.assertEqual(etape(8),4)
    def test_etape_contrats(self):
        for n in (0,-1,True,2.5):
            with self.assertRaises(ValueError): etape(n)

if __name__ == "__main__": unittest.main()
