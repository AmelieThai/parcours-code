import sqlite3
import unittest
from jointures_sql import synthese


class JointuresTests(unittest.TestCase):
    def test_jointure_et_agregat(self):
        self.assertEqual(synthese([(1, "A"), (2, "B")], [(1, 100), (1, 50)]),
                         [(1, "A", 2, 150), (2, "B", 0, 0)])

    def test_vide_et_chaine_sql(self):
        self.assertEqual(synthese([], []), [])
        nom = "X'); DROP TABLE clients; --"
        self.assertEqual(synthese([(1, nom)], []), [(1, nom, 0, 0)])

    def test_integrite_et_montants(self):
        with self.assertRaises(sqlite3.IntegrityError):
            synthese([(1, "A")], [(2, 50)])
        with self.assertRaises(ValueError):
            synthese([(1, "A")], [(1, -1)])


if __name__ == "__main__":
    unittest.main()
