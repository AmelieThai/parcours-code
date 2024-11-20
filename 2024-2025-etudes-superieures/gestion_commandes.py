"""Consigne : appliquer une commande atomiquement à un stock en mémoire.

Exemple : traiter({'PLA': 3}, {'PLA': 2}) retourne {'PLA': 1}
sans modifier l'entrée. Une demande impossible ne retire aucun article.
"""


def traiter(stock, commande):
    def entier(x, minimum):
        return isinstance(x, int) and not isinstance(x, bool) and x >= minimum

    if any(not isinstance(ref, str) or not ref or not entier(q, 0) for ref, q in stock.items()):
        raise ValueError("Le stock doit associer des références à des entiers non négatifs.")
    for reference, quantite in commande.items():
        if not entier(quantite, 1):
            raise ValueError("Chaque quantité commandée doit être un entier positif.")
        if reference not in stock:
            raise KeyError(reference)
        if quantite > stock[reference]:
            raise ValueError("Stock insuffisant : " + reference)
    resultat = stock.copy()
    for reference, quantite in commande.items():
        resultat[reference] -= quantite
    return resultat


if __name__ == "__main__":
    print(traiter({"PLA": 3, "PETG": 2}, {"PLA": 2, "PETG": 1}))
