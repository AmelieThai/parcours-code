"""Exercice 1 : calculer un prix toutes taxes comprises."""


def prix_ttc(prix_ht: float, taux_tva: float = 20.0) -> float:
    """Renvoie le prix TTC arrondi au centime ; le taux est un pourcentage.

    Précondition : prix_ht et taux_tva sont des nombres positifs ou nuls.
    L'arrondi utilisé est celui de Python, adapté ici à un exercice scolaire.
    """
    if prix_ht < 0 or taux_tva < 0:
        raise ValueError("Le prix et le taux doivent être positifs ou nuls.")
    return round(prix_ht * (1 + taux_tva / 100), 2)


if __name__ == "__main__":
    print(f"12,50 € HT à 20 % : {prix_ttc(12.50):.2f} € TTC")
