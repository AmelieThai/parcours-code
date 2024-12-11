"""Consigne : calculer des indicateurs à partir de lignes de ventes.

Chaque tuple (quantité, prix unitaire en centimes) représente une commande
à une ligne. Exemple : [(2, 100), (1, 400)] -> CA 600, panier moyen 300.
Le modèle ignore remises, remboursements et taxes ; le grain est explicite.
"""
from fractions import Fraction


def resumer_ventes(ventes):
    total, quantites, commandes = 0, 0, 0
    for quantite, prix in ventes:
        if any(isinstance(v, bool) or not isinstance(v, int) for v in (quantite, prix)) or quantite <= 0 or prix < 0:
            raise ValueError("Quantité entière positive et prix entier non négatif requis.")
        total += quantite * prix
        quantites += quantite
        commandes += 1
    return {"ca_centimes": total, "commandes": commandes, "unites": quantites,
            "panier_moyen_centimes": Fraction(total, commandes) if commandes else Fraction(0)}


if __name__ == "__main__":
    print(resumer_ventes([(2, 100), (1, 400)]))
