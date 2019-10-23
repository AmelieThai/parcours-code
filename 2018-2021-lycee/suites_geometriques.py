"""Construire une suite géométrique par multiplications successives.

Consigne : u_0 vaut initial, chaque terme suivant vaut le précédent fois raison.
Exemple : suite(3, 2, 4) == [3, 6, 12, 24]. Les termes comptent à partir de u_0.
"""
import math


def suite(initial, raison, n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("Le nombre de termes doit être un entier positif ou nul.")
    for valeur in (initial, raison):
        if isinstance(valeur, bool) or not isinstance(valeur, (int, float)) or not math.isfinite(valeur):
            raise ValueError("Le terme initial et la raison doivent être des nombres finis.")
    valeurs = []
    courant = initial
    for _ in range(n):
        valeurs.append(courant)
        courant *= raison
    return valeurs


if __name__ == "__main__":
    print(suite(100, 1.05, 5))
