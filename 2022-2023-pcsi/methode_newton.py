"""Consigne : résoudre f(x)=0 en itérant x <- x-f(x)/f'(x).

Exemple : newton(lambda x:x*x-2, lambda x:2*x, 1) approche sqrt(2).
La convergence dépend du point initial ; une limite d'itérations est imposée.
"""
import math


def newton(f,derivee,x0,tolerance=1e-10,max_iterations=100):
    if not math.isfinite(x0) or not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Point initial fini et tolérance finie positive requis.")
    if isinstance(max_iterations,bool) or not isinstance(max_iterations,int) or max_iterations <= 0:
        raise ValueError("Le nombre d'itérations doit être entier positif.")
    x=float(x0)
    for _ in range(max_iterations):
        valeur=f(x)
        if not math.isfinite(valeur): raise ValueError("Valeur non finie.")
        if abs(valeur) <= tolerance: return x
        pente=derivee(x)
        if not math.isfinite(pente) or pente == 0: raise ValueError("Dérivée nulle ou non finie.")
        x -= valeur/pente
        if not math.isfinite(x): raise ValueError("Itération non finie.")
    valeur=f(x)
    if not math.isfinite(valeur): raise ValueError("Valeur non finie.")
    if abs(valeur) <= tolerance: return x
    raise RuntimeError("La convergence n'a pas été atteinte.")


if __name__ == '__main__':
    print(newton(lambda x:x*x-2,lambda x:2*x,1))
