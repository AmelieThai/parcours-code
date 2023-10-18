"""Consigne : calculer la corrélation de Pearson entre deux séries finies.

Exemple : pearson([1,2,3],[2,4,6]) donne 1.
La corrélation est indéfinie pour une série constante et n'implique pas causalité.
"""
import math


def pearson(x,y):
    xs,ys=list(x),list(y)
    if len(xs)!=len(ys) or len(xs)<2:
        raise ValueError("Deux séries de même taille, avec au moins deux points, sont requises.")
    if any(not math.isfinite(v) for v in xs+ys): raise ValueError("Les données doivent être finies.")
    mx,my=math.fsum(xs)/len(xs),math.fsum(ys)/len(ys)
    dx=[v-mx for v in xs]
    dy=[v-my for v in ys]
    vx,vy=math.fsum(v*v for v in dx),math.fsum(v*v for v in dy)
    if vx==0 or vy==0: raise ValueError("La corrélation d'une série constante est indéfinie.")
    resultat=math.fsum(a*b for a,b in zip(dx,dy))/(math.sqrt(vx)*math.sqrt(vy))
    if not math.isfinite(resultat): raise ValueError("Amplitude trop importante pour ce calcul direct.")
    return max(-1.0,min(1.0,resultat))


if __name__ == '__main__':
    print(pearson([1,2,3,4],[2,3,7,8]))
