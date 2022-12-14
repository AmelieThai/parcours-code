"""Consigne : approcher f'(x) par (f(x+h)-f(x-h))/(2h).

Exemple : derivee_centree(math.sin,0,1e-5) approche 1.
Diminuer h réduit d'abord l'erreur de troncature puis amplifie l'arrondi.
"""
import math


def derivee_centree(f,x,h=1e-5):
    if not math.isfinite(x) or not math.isfinite(h) or h <= 0:
        raise ValueError("x fini et h fini strictement positif requis.")
    gauche,droite=f(x-h),f(x+h)
    if not math.isfinite(gauche) or not math.isfinite(droite):
        raise ValueError("La fonction doit être finie aux points évalués.")
    return (droite-gauche)/(2*h)


if __name__ == '__main__':
    for pas in [0.1,0.01,0.001]: print(pas,derivee_centree(math.sin,0,pas))
