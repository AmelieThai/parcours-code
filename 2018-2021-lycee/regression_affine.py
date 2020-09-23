"""Ajuster y = a*x + b par la méthode des moindres carrés.

Consigne : centrer les données, calculer covariance et variance de x.
Il faut au moins deux points finis et des x non tous égaux.
Exemple : ajuster([0, 1, 2], [1, 3, 5]) == (2.0, 1.0).
"""
import math


def ajuster(x, y):
    x, y = list(x), list(y)
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Il faut autant d'abscisses que d'ordonnées, au moins deux.")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in x + y):
        raise ValueError("Les coordonnées doivent être des nombres finis.")
    moyenne_x = math.fsum(x) / len(x)
    moyenne_y = math.fsum(y) / len(y)
    variance = math.fsum((v - moyenne_x) ** 2 for v in x)
    if variance == 0:
        raise ValueError("Les abscisses doivent varier.")
    covariance = math.fsum((a - moyenne_x) * (b - moyenne_y) for a, b in zip(x, y))
    pente = covariance / variance
    return pente, moyenne_y - pente * moyenne_x


if __name__ == "__main__":
    print(ajuster([0, 1, 2, 3], [1.1, 2.9, 5.1, 6.9]))
