"""Consigne : évaluer une courbe de Bézier par l'algorithme de De Casteljau.

Exemple : point_bezier([(0,0),(1,2),(2,0)], 0.5) donne (1,1).
Le paramètre t est dans [0,1] ; les points sont dans le plan. Coût O(N²).
Inspiration générique art/calcul géométrique, sans attribution à un cours.
"""
import math


def point_bezier(points, t):
    points = list(points)
    if not points or not math.isfinite(t) or not 0 <= t <= 1:
        raise ValueError("Points non vides et paramètre t dans [0,1] requis.")
    if any(len(p) != 2 or any(not math.isfinite(v) for v in p) for p in points):
        raise ValueError("Les points doivent avoir deux coordonnées finies.")
    travail = [(float(x), float(y)) for x, y in points]
    while len(travail) > 1:
        travail = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1])
                   for a, b in zip(travail, travail[1:])]
    return travail[0]


if __name__ == "__main__":
    print([point_bezier([(0, 0), (1, 2), (2, 0)], i / 4) for i in range(5)])
