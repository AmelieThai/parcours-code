"""Consigne : calculer un flot maximal entier par Edmonds-Karp.

Exemple : flot_maximal({'S':{'A':3},'A':{'T':2},'T':{}}, 'S','T')
donne 2. Capacités entières non négatives ; coût O(V*E²).
Les capacités inverses du réseau résiduel permettent de réviser un chemin.
"""
from collections import deque


def flot_maximal(capacites, source, puits):
    sommets = set(capacites)
    for voisins in capacites.values():
        sommets.update(voisins)
    if source == puits or source not in sommets or puits not in sommets:
        raise ValueError("Source et puits doivent être distincts et présents.")
    residuel = {v: {} for v in sommets}
    for a, voisins in capacites.items():
        for b, capacite in voisins.items():
            if isinstance(capacite, bool) or not isinstance(capacite, int) or capacite < 0:
                raise ValueError("Les capacités doivent être des entiers non négatifs.")
            residuel[a][b] = capacite
            residuel[b].setdefault(a, 0)
    total = 0
    while True:
        parents = {source: None}
        file = deque([source])
        while file and puits not in parents:
            a = file.popleft()
            for b, capacite in residuel[a].items():
                if capacite > 0 and b not in parents:
                    parents[b] = a
                    file.append(b)
        if puits not in parents:
            return total
        debit = None
        courant = puits
        while courant != source:
            precedent = parents[courant]
            capacite = residuel[precedent][courant]
            debit = capacite if debit is None else min(debit, capacite)
            courant = precedent
        courant = puits
        while courant != source:
            precedent = parents[courant]
            residuel[precedent][courant] -= debit
            residuel[courant][precedent] += debit
            courant = precedent
        total += debit


if __name__ == "__main__":
    print(flot_maximal({"S": {"A": 3}, "A": {"T": 2}, "T": {}}, "S", "T"))
