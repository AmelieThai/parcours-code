"""Consigne : approcher ∫₀ᵀ f(t) exp(-s*t) dt par trapèzes, s>=0 réel.

Exemple : laplace_finie(lambda t:1,2,5) approche (1-exp(-10))/2.
Il s'agit d'une intégrale FINIE, pas directement de la transformée sur [0,+inf[.
L'erreur de troncature au-delà de T doit être étudiée séparément de la quadrature.
"""
import math


def laplace_finie(f,s,horizon,n=2000):
    if not math.isfinite(s) or s<0 or not math.isfinite(horizon) or horizon<=0:
        raise ValueError("s fini non négatif et horizon fini positif requis.")
    if isinstance(n,bool) or not isinstance(n,int) or n<=0:
        raise ValueError("n doit être un entier positif.")
    pas=horizon/n
    termes=[]
    for i in range(n+1):
        t=i*pas
        valeur=f(t)
        if not math.isfinite(valeur): raise ValueError("Le signal doit rester fini.")
        poids=.5 if i in (0,n) else 1
        termes.append(poids*valeur*math.exp(-s*t))
    return pas*math.fsum(termes)


if __name__ == '__main__':
    print(laplace_finie(lambda t:1,2,5))
