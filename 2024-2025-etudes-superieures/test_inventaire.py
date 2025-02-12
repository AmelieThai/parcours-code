"""Tests du corrigé inventaire."""

import unittest
from inventaire import Article, Inventaire


class InventaireTests(unittest.TestCase):
    def setUp(self):
        self.article = Article("PLA", "Bobine", 1990)
        self.stock = Inventaire()

    def test_flux_et_valeur(self):
        self.stock.ajouter(self.article, 3)
        self.stock.retirer("PLA", 2)
        self.assertEqual(self.stock.quantite("PLA"), 1)
        self.assertEqual(self.stock.valeur_centimes(), 1990)

    def test_retrait_refuse_sans_mutation(self):
        self.stock.ajouter(self.article)
        with self.assertRaises(ValueError):
            self.stock.retirer("PLA", 2)
        self.assertEqual(self.stock.quantite("PLA"), 1)

    def test_reference_coherente(self):
        self.stock.ajouter(self.article)
        with self.assertRaises(ValueError):
            self.stock.ajouter(Article("PLA", "Autre", 999))

    def test_instances_independantes(self):
        self.stock.ajouter(self.article)
        self.assertEqual(Inventaire().valeur_centimes(), 0)

    def test_validation(self):
        with self.assertRaises(ValueError):
            Article("", "Bobine", 100)
        with self.assertRaises(ValueError):
            Article("A", "Bobine", -1)
        with self.assertRaises(ValueError):
            self.stock.ajouter(self.article, 1.5)
        with self.assertRaises(KeyError):
            self.stock.retirer("inconnu")


if __name__ == "__main__":
    unittest.main()
