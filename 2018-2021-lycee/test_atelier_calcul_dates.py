import unittest
from atelier_calcul_dates import est_bissextile


class AtelierTests(unittest.TestCase):
    def test_bissextiles_reference(self):
        self.assertTrue(est_bissextile(2000)); self.assertTrue(est_bissextile(2020)); self.assertFalse(est_bissextile(1900))
    def test_bissextiles_contrats(self):
        for annee in (0,10000,True,2000.5):
            with self.assertRaises(ValueError): est_bissextile(annee)

if __name__ == "__main__": unittest.main()
