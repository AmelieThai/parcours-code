"""Consigne : lister les diviseurs positifs d'un entier positif dans l'ordre.
Exemple : diviseurs(12) == [1,2,3,4,6,12].
"""
import math

def diviseurs(n):
    if isinstance(n,bool) or not isinstance(n,int) or n<=0: raise ValueError('Entier positif requis.')
    petits=[]; grands=[]
    for d in range(1,math.isqrt(n)+1):
        if n%d==0:
            petits.append(d)
            if d*d!=n: grands.append(n//d)
    return petits+grands[::-1]


def est_parfait(n):
    return sum(diviseurs(n)[:-1])==n


if __name__ == '__main__':
    print(diviseurs(12))
