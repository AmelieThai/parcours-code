"""Consigne : approcher y'=f(t,y) avec Euler explicite à pas constant.

Exemple : euler(lambda t,y:2,0,1,3,4)[-1] donne (1.0,5.0).
La méthode est d'ordre un ; le choix du pas conditionne précision et stabilité.
"""
import math


def euler(f,a,b,y0,n):
    if any(not math.isfinite(v) for v in (a,b,y0)):
        raise ValueError("Les bornes et la valeur initiale doivent être finies.")
    if isinstance(n,bool) or not isinstance(n,int) or n <= 0:
        raise ValueError("n doit être un entier positif.")
    if a==b: return [(a,float(y0))]
    h=(b-a)/n
    y=float(y0)
    points=[(a,y)]
    for i in range(n):
        t=a+i*h
        pente=f(t,y)
        if not math.isfinite(pente): raise ValueError("La dérivée doit rester finie.")
        y += h*pente
        if not math.isfinite(y): raise ValueError("La trajectoire diverge numériquement.")
        points.append((b if i==n-1 else a+(i+1)*h,y))
    return points


if __name__ == '__main__':
    print(euler(lambda t,y:y,0,1,1,100)[-1])
