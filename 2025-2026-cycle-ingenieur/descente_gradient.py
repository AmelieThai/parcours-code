"""Consigne : approcher un point stationnaire par descente à pas fixe.

Exemple : minimiser(lambda x: 2*(x-3), 0) approche x=3.
La convergence dépend de la fonction et du pas ; stationnaire ne signifie
pas minimum global. Le critère d'arrêt porte sur la norme du gradient.
"""
import math


def minimiser(gradient, x0, pas=0.1, tolerance=1e-8, max_iterations=1000):
    if any(not math.isfinite(v) for v in (x0, pas, tolerance)) or pas <= 0 or tolerance <= 0:
        raise ValueError("Point fini, pas et tolérance strictement positifs requis.")
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int) or max_iterations < 0:
        raise ValueError("Le nombre d'itérations doit être un entier non négatif.")
    x = float(x0)
    for iteration in range(max_iterations + 1):
        g = gradient(x)
        if not math.isfinite(g):
            raise ArithmeticError("Le gradient n'est pas fini.")
        if abs(g) <= tolerance:
            return x, iteration
        if iteration == max_iterations:
            break
        x -= pas * g
        if not math.isfinite(x):
            raise ArithmeticError("La descente diverge.")
    raise RuntimeError("Convergence non obtenue ; revoir le pas ou le modèle.")


if __name__ == "__main__":
    print(minimiser(lambda x: 2 * (x - 3), 0))
