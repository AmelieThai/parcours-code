"""Consigne : calculer la quadrature composite de Simpson avec n pair.

Exemple : simpson(lambda x:x*x*x,0,1,10) vaut 0.25 à l'arrondi près.
Les polynômes de degré <=3 sont intégrés exactement à l'arrondi près.
"""
import math


def simpson(f,a,b,n=100):
    if any(not math.isfinite(v) for v in (a,b)):
        raise ValueError("Les bornes doivent être finies.")
    if isinstance(n,bool) or not isinstance(n,int) or n<=0 or n%2:
        raise ValueError("n doit être un entier pair strictement positif.")
    if a==b: return 0.0
    h=(b-a)/n
    termes=[]
    for i in range(n+1):
        valeur=f(a+i*h)
        if not math.isfinite(valeur): raise ValueError("La fonction doit être finie.")
        poids=1 if i in (0,n) else (4 if i%2 else 2)
        termes.append(poids*valeur)
    return h*math.fsum(termes)/3


if __name__ == '__main__':
    print(simpson(math.sin,0,math.pi))
