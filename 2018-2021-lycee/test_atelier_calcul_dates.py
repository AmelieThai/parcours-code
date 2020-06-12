import unittest
from atelier_calcul_dates import est_bissextile
from atelier_calcul_dates import jours_entre

class AtelierTests(unittest.TestCase):
    def test_bissextiles_reference(self):
        self.assertTrue(est_bissextile(2000)); self.assertTrue(est_bissextile(2020)); self.assertFalse(est_bissextile(1900))
    def test_bissextiles_contrats(self):
        for annee in (0,10000,True,2000.5):
            with self.assertRaises(ValueError): est_bissextile(annee)

    def test_jours_reference_et_signe(self):
        self.assertEqual(jours_entre('2020-02-28','2020-03-01'),2)
        self.assertEqual(jours_entre('2021-03-01','2021-02-28'),-1)
        self.assertEqual(jours_entre('2020-01-01','2020-01-01'),0)
    def test_jours_dates_invalides(self):
        for texte in ('2021-02-29','20200101','2020-13-01'):
            with self.assertRaises(ValueError): jours_entre(texte,'2020-01-01')

if __name__ == "__main__": unittest.main()
