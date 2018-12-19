"""Séparer des entiers pairs et impairs en conservant leur ordre.

Consigne : utiliser le reste de la division par deux sans modifier l'entrée.
Exemple : classer([3, 0, -2]) == {'pairs': [0, -2], 'impairs': [3]}.
"""


def classer(entiers):
    resultat = {"pairs": [], "impairs": []}
    for valeur in entiers:
        if isinstance(valeur, bool) or not isinstance(valeur, int):
            raise ValueError("Chaque valeur doit être un entier.")
        resultat["pairs" if valeur % 2 == 0 else "impairs"].append(valeur)
    return resultat


if __name__ == "__main__":
    print(classer(range(-3, 5)))
