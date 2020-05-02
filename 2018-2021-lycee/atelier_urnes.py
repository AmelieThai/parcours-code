"""Consigne : probabilité de r rouges et b bleues, sans remise, sans ordre.
Exemple : probabilite(3,2,1,1) == Fraction(3,5). Toutes les boules sont équiprobables.
"""
from fractions import Fraction
import math

def _entiers(*valeurs):
    if any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in valeurs):
        raise ValueError('Effectifs entiers non négatifs requis.')

def probabilite(rouges,bleues,r,b):
    _entiers(rouges,bleues,r,b)
    if r>rouges or b>bleues: return Fraction(0)
    return Fraction(math.comb(rouges,r)*math.comb(bleues,b),math.comb(rouges+bleues,r+b))


def loi_rouges(rouges,bleues,tirages):
    _entiers(rouges,bleues,tirages)
    if tirages>rouges+bleues: raise ValueError('Trop de tirages sans remise.')
    return {r:probabilite(rouges,bleues,r,tirages-r) for r in range(max(0,tirages-bleues),min(rouges,tirages)+1)}


if __name__ == '__main__':
    print(probabilite(3,2,1,1))
