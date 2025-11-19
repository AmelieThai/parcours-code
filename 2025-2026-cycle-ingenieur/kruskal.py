"""Consigne : trouver un arbre couvrant de poids minimal par Kruskal.

Exemple : arbre_couvrant(3, [(0,1,2),(1,2,1),(0,2,5)]) coûte 3.
Les sommets sont 0..n-1. Graphe non orienté, poids négatifs permis.
Le tri domine le coût : O(E log E). Un graphe non connexe est refusé.
"""
import math


def arbre_couvrant(nombre_sommets, aretes):
    if isinstance(nombre_sommets, bool) or not isinstance(nombre_sommets, int) or nombre_sommets < 0:
        raise ValueError("Le nombre de sommets doit être un entier non négatif.")
    aretes = list(aretes)
    for a, b, poids in aretes:
        if any(isinstance(v, bool) or not isinstance(v, int) or not 0 <= v < nombre_sommets for v in (a, b)):
            raise ValueError("Sommet hors du graphe.")
        if not math.isfinite(poids):
            raise ValueError("Les poids doivent être finis.")
    parents = list(range(nombre_sommets))
    tailles = [1] * nombre_sommets

    def racine(v):
        while parents[v] != v:
            parents[v] = parents[parents[v]]
            v = parents[v]
        return v

    arbre, total = [], 0
    for a, b, poids in sorted(aretes, key=lambda e: e[2]):
        ra, rb = racine(a), racine(b)
        if ra == rb:
            continue
        if tailles[ra] < tailles[rb]:
            ra, rb = rb, ra
        parents[rb] = ra
        tailles[ra] += tailles[rb]
        arbre.append((a, b, poids))
        total += poids
    if len(arbre) != max(0, nombre_sommets - 1):
        raise ValueError("Le graphe n'est pas connexe.")
    return arbre, total


if __name__ == "__main__":
    print(arbre_couvrant(3, [(0, 1, 2), (1, 2, 1), (0, 2, 5)]))
