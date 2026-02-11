"""Plus courts chemins dans un graphe orienté à poids non négatifs."""
import heapq
import itertools
import math


def distances_minimales(graphe, depart):
    """Le graphe associe chaque sommet à un dictionnaire voisin -> poids.

    Inclut les sommets mentionnés uniquement comme destinations. Un sommet
    inaccessible reçoit math.inf. Le compteur dans le tas évite de comparer
    les sommets entre eux quand leurs distances sont égales.
    """
    sommets = set(graphe)
    for voisins in graphe.values():
        for voisin, poids in voisins.items():
            if not math.isfinite(poids) or poids < 0:
                raise ValueError("Tous les poids doivent être finis et non négatifs.")
            sommets.add(voisin)
    if depart not in sommets:
        raise ValueError("Le sommet de départ doit appartenir au graphe.")
    distances = dict.fromkeys(sommets, math.inf)
    distances[depart] = 0
    compteur = itertools.count()
    tas = [(0, next(compteur), depart)]
    while tas:
        distance, _, sommet = heapq.heappop(tas)
        if distance != distances[sommet]:
            continue  # ancienne entrée rendue inutile par un meilleur chemin
        for voisin, poids in graphe.get(sommet, {}).items():
            candidat = distance + poids
            if candidat < distances[voisin]:
                distances[voisin] = candidat
                heapq.heappush(tas, (candidat, next(compteur), voisin))
    return distances


if __name__ == "__main__":
    reseau = {"A": {"B": 4, "C": 1}, "B": {}, "C": {"B": 2}}
    print(distances_minimales(reseau, "A"))  # A: 0, C: 1, B: 3
