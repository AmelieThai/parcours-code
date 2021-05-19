"""Consigne : approcher l'intégrale de f sur [a,b] par échantillons uniformes.

Exemple : estimer_integrale(lambda x:x*x, 0, 1, 50000) approche 1/3.
L'erreur est aléatoire ; une graine fixe facilite la comparaison des essais.
"""
import math
import random


def estimer_integrale(f, a, b, n=10000, graine=42):
    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Les bornes doivent être finies.")
    if isinstance(n, bool) or not isinstance(n,int) or n <= 0:
        raise ValueError("n doit être un entier positif.")
    if a == b:
        return 0.0
    rng = random.Random(graine)
    valeurs = []
    for _ in range(n):
        y=f(a+(b-a)*rng.random())
        if not math.isfinite(y):
            raise ValueError("La fonction doit être finie aux points tirés.")
        valeurs.append(y)
    return (b-a)*math.fsum(valeurs)/n


if __name__ == '__main__':
    print(estimer_integrale(lambda x:x*x,0,1,50000))
