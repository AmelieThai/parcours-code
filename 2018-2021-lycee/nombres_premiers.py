"""Tester si un entier est premier par divisions jusqu'à sa racine carrée.

Consigne : exclure n < 2, traiter 2, puis tester les diviseurs impairs.
Exemple : est_premier(97) == True ; est_premier(49) == False.
"""
import math


def est_premier(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("Le nombre doit être entier.")
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for diviseur in range(3, math.isqrt(n) + 1, 2):
        if n % diviseur == 0:
            return False
    return True


if __name__ == "__main__":
    print([n for n in range(2, 50) if est_premier(n)])
