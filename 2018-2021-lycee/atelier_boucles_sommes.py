"""Consigne : calculer 1²+2²+...+n² avec une boucle, n entier non négatif.
Exemple : somme_carres(3) == 14.
"""
import math

def _nombre(n):
    if isinstance(n,bool) or not isinstance(n,int) or n<0: raise ValueError('Entier non négatif requis.')

def somme_carres(n):
    _nombre(n); total=0
    for k in range(1,n+1): total+=k*k
    return total


if __name__ == '__main__':
    print(somme_carres(3))
