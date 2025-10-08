"""Trouver un chemin minimal dans un graphe non pondéré par BFS."""

from collections import deque


def plus_court_chemin(graphe, depart, arrivee):
    """Retourner le chemin, ou None s'il n'existe pas.

    graphe est un dictionnaire sommet -> liste de voisins. Un sommet
    seulement cité comme voisin est accepté ; sa liste sortante est vide.
    Les sommets absents du graphe et de ses voisins sont inconnus.
    """
    sommets = set(graphe)
    for voisins in graphe.values():
        sommets.update(voisins)
    if depart not in sommets or arrivee not in sommets:
        raise ValueError("Le départ et l'arrivée doivent être des sommets connus.")
    file = deque([depart])
    parents = {depart: None}
    while file:
        sommet = file.popleft()
        if sommet == arrivee:
            chemin = []
            while True:
                chemin.append(sommet)
                if sommet == depart:
                    break
                sommet = parents[sommet]
            return chemin[::-1]
        for voisin in graphe.get(sommet, ()):
            if voisin not in parents:
                parents[voisin] = sommet
                file.append(voisin)
    return None


if __name__ == "__main__":
    reseau = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": ["E"], "E": []}
    print(plus_court_chemin(reseau, "A", "E"))  # ['A', 'C', 'E']
