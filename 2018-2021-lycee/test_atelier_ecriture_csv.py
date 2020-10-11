import unittest
from atelier_ecriture_csv import ecrire_mesures

class AtelierTests(unittest.TestCase):

    def test_ecriture_reference(self):
        import csv
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            p = Path(d) / 'x.csv'
            self.assertEqual(ecrire_mesures(p, [2, 4]), 2)
            with p.open(newline='') as f:
                self.assertEqual(list(csv.reader(f)), [['index', 'valeur'], ['0', '2'], ['1', '4']])
if __name__ == '__main__':
    unittest.main()
