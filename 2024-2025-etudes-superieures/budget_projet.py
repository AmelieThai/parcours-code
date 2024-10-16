"""Consigne : totaliser un budget de projet en centimes entiers.

Exemple : bilan([('Capteur', 2, 1250)], 3000) donne un coût de
2500 et un reste de 500 centimes. Taxes et devises hors périmètre.
"""


def bilan(lignes, budget_centimes):
    def entier_naturel(x):
        return isinstance(x, int) and not isinstance(x, bool) and x >= 0

    if not entier_naturel(budget_centimes):
        raise ValueError("Le budget doit être un nombre entier de centimes non négatif.")
    cout = 0
    for libelle, quantite, prix in lignes:
        if not isinstance(libelle, str) or not libelle.strip() or not entier_naturel(quantite) or not entier_naturel(prix):
            raise ValueError("Libellé non vide, quantité et prix entiers non négatifs requis.")
        cout += quantite * prix
    return {"cout_centimes": cout, "reste_centimes": budget_centimes - cout, "depassement": cout > budget_centimes}


if __name__ == "__main__":
    print(bilan([("Capteur", 2, 1250), ("Câble", 3, 200)], 4000))
