import unittest
from atelier_horloge import formater
from atelier_horloge import ecart_minutes

class AtelierTests(unittest.TestCase):
    def test_format_reference(self):
        self.assertEqual(formater(1501),'01:01')
        self.assertEqual(formater(1439),'23:59')
    def test_format_zero_et_erreurs(self):
        self.assertEqual(formater(0),'00:00')
        for n in (-1,True,2.5):
            with self.assertRaises(ValueError): formater(n)

    def test_ecart_nocturne(self):
        self.assertEqual(ecart_minutes('23:45','00:15'),30)
        self.assertEqual(ecart_minutes('08:00','09:30'),90)
    def test_ecart_identique_et_contrats(self):
        self.assertEqual(ecart_minutes('12:00','12:00'),0)
        for h in ('24:00','12:60','2:30','abcde'):
            with self.assertRaises(ValueError): ecart_minutes(h,'12:00')

if __name__ == "__main__": unittest.main()
