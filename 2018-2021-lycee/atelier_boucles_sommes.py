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


def somme_geometrique(raison,n):
    """Sommer 1+q+...+q^(n-1), y compris q=1 ; n=0 donne 0."""
    _nombre(n)
    if isinstance(raison,bool) or not isinstance(raison,(int,float)) or not math.isfinite(raison):
        raise ValueError('Raison numérique finie requise.')
    total=0; terme=1
    for _ in range(n):
        total+=terme; terme*=raison
    return total


if __name__ == '__main__':
    print(somme_carres(3))
