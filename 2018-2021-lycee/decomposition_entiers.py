"""Décomposer un entier positif en facteurs premiers avec répétitions.

Consigne : diviser successivement par les petits diviseurs ; 1 donne [].
Exemple : facteurs_premiers(360) == [2, 2, 2, 3, 3, 5].
"""


def facteurs_premiers(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Le nombre doit être un entier strictement positif.")
    facteurs = []
    diviseur = 2
    while diviseur * diviseur <= n:
        while n % diviseur == 0:
            facteurs.append(diviseur)
            n //= diviseur
        diviseur += 1
    if n > 1:
        facteurs.append(n)
    return facteurs


if __name__ == "__main__":
    print(facteurs_premiers(360))
