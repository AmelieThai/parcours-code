"""Consigne : lister les nombres premiers <= n avec un tableau de marquage.

Exemple : premiers_jusqua(10) donne [2,3,5,7].
On commence le marquage à p*p, les multiples plus petits étant déjà traités.
"""
import math


def premiers_jusqua(n):
    if isinstance(n,bool) or not isinstance(n,int) or n < 0:
        raise ValueError("n doit être un entier positif ou nul.")
    if n < 2:
        return []
    premier=[True]*(n+1)
    premier[0]=premier[1]=False
    for p in range(2,math.isqrt(n)+1):
        if premier[p]:
            for multiple in range(p*p,n+1,p):
                premier[multiple]=False
    return [i for i in range(2,n+1) if premier[i]]


if __name__ == '__main__':
    print(premiers_jusqua(50))
