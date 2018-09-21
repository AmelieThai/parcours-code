import unittest
from atelier_horloge import formater


class AtelierTests(unittest.TestCase):
    def test_format_reference(self):
        self.assertEqual(formater(1501),'01:01')
        self.assertEqual(formater(1439),'23:59')
    def test_format_zero_et_erreurs(self):
        self.assertEqual(formater(0),'00:00')
        for n in (-1,True,2.5):
            with self.assertRaises(ValueError): formater(n)

if __name__ == "__main__": unittest.main()
