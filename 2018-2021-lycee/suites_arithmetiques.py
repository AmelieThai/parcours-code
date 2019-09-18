"""Construire les n premiers termes d'une suite arithmétique.

Consigne : pour u_0 initial et une raison r, utiliser u_k = initial + k*r.
Exemple : suite(2, 3, 4) == [2, 5, 8, 11]. n == 0 donne [].
"""
import math


def suite(initial, raison, n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("Le nombre de termes doit être un entier positif ou nul.")
    for valeur in (initial, raison):
        if isinstance(valeur, bool) or not isinstance(valeur, (int, float)) or not math.isfinite(valeur):
            raise ValueError("Le terme initial et la raison doivent être des nombres finis.")
    return [initial + k * raison for k in range(n)]


if __name__ == "__main__":
    print(suite(2, 3, 6))
