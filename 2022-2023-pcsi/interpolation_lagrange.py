"""Consigne : évaluer le polynôme de Lagrange interpolant des points.

Exemple : interpoler([0,1,2],[0,1,4],1.5) donne 2.25.
Cette formule directe coûte O(n²) ; beaucoup de points peuvent amplifier l'erreur.
"""
import math


def interpoler(abscisses,ordonnees,x):
    xs,ys=list(abscisses),list(ordonnees)
    if not xs or len(xs)!=len(ys): raise ValueError("Listes non vides de même taille requises.")
    if not math.isfinite(x) or any(not math.isfinite(v) for v in xs+ys):
        raise ValueError("Les valeurs doivent être finies.")
    if len(set(xs))!=len(xs): raise ValueError("Les abscisses doivent être distinctes.")
    termes=[]
    for i,yi in enumerate(ys):
        base=1.0
        for j,xj in enumerate(xs):
            if i!=j: base *= (x-xj)/(xs[i]-xj)
        termes.append(yi*base)
    return math.fsum(termes)


if __name__ == '__main__':
    print(interpoler([0,1,2],[0,1,4],1.5))
