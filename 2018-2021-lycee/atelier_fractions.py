"""Consigne : réduire une fraction entière avec dénominateur positif.
Exemple : simplifier(6,-8) == (-3,4). Un dénominateur nul est refusé.
"""
import math

def simplifier(numerateur,denominateur):
    if any(isinstance(x,bool) or not isinstance(x,int) for x in (numerateur,denominateur)) or denominateur==0:
        raise ValueError('Entiers et dénominateur non nul requis.')
    diviseur=math.gcd(numerateur,denominateur)
    if denominateur<0: diviseur=-diviseur
    return numerateur//diviseur,denominateur//diviseur


if __name__ == '__main__':
    print(simplifier(6,-8))
