import unittest
from atelier_calcul_dates import est_bissextile

class AtelierTests(unittest.TestCase):

    def test_bissextiles_reference(self):
        self.assertTrue(est_bissextile(2000))
        self.assertTrue(est_bissextile(2020))
        self.assertFalse(est_bissextile(1900))
if __name__ == '__main__':
    unittest.main()
