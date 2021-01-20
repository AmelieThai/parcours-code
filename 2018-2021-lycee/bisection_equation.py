"""Consigne : approcher une racine d'une fonction continue sur [a,b].

Exemple : bissecter(lambda x: x*x-2, 0, 2) approche sqrt(2).
La continuité et le changement de signe sont des préconditions mathématiques.
"""
import math


def bissecter(f, a, b, tolerance=1e-10, max_iterations=200):
    if not math.isfinite(a) or not math.isfinite(b) or a >= b:
        raise ValueError("Il faut deux bornes finies avec a < b.")
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("La tolérance doit être finie et positive.")
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int) or max_iterations <= 0:
        raise ValueError("Le nombre d'itérations doit être entier positif.")
    fa, fb = f(a), f(b)
    if not math.isfinite(fa) or not math.isfinite(fb):
        raise ValueError("Les valeurs doivent être finies.")
    if fa == 0:
        return a
    if fb == 0:
        return b
    if (fa > 0) == (fb > 0):
        raise ValueError("Les valeurs aux bornes doivent avoir des signes opposés.")
    for _ in range(max_iterations):
        milieu = a + (b-a)/2
        fm = f(milieu)
        if not math.isfinite(fm):
            raise ValueError("La fonction doit rester finie.")
        if fm == 0 or (b-a)/2 <= tolerance:
            return milieu
        if (fa > 0) == (fm > 0):
            a, fa = milieu, fm
        else:
            b = milieu
    raise RuntimeError("La précision demandée n'a pas été atteinte.")


if __name__ == '__main__':
    print(bissecter(lambda x: x*x-2, 0, 2))
