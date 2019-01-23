"""Calculer le PGCD de deux entiers avec l'algorithme d'Euclide.

Consigne : remplacer (a,b) par (b,a%b) jusqu'à b == 0 ; accepter les signes.
Convention : pgcd(0, 0) == 0. Exemple : pgcd(84, 30) == 6.
"""


def pgcd(a, b):
    if any(isinstance(n, bool) or not isinstance(n, int) for n in (a, b)):
        raise ValueError("Les deux valeurs doivent être entières.")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    print(pgcd(84, 30))
