"""Consigne : répartir des tâches indépendantes par l'heuristique LPT.

Exemple : ordonnancer([4,3,3,2], 2) donne des charges [6,6].
Les tâches les plus longues sont placées sur la machine la moins chargée.
L'heuristique ne garantit pas toujours l'optimum ; pas de dates de libération,
de préemption ou de dépendances. Coût O(N log N + N log M).
"""
import heapq
import math


def ordonnancer(durees, nombre_machines):
    if isinstance(nombre_machines, bool) or not isinstance(nombre_machines, int) or nombre_machines <= 0:
        raise ValueError("Le nombre de machines doit être un entier positif.")
    durees = list(durees)
    if any(isinstance(t, bool) or not math.isfinite(t) or t < 0 for t in durees):
        raise ValueError("Les durées doivent être finies et non négatives.")
    affectations = [[] for _ in range(nombre_machines)]
    tas = [(0, machine) for machine in range(nombre_machines)]
    heapq.heapify(tas)
    for indice, duree in sorted(enumerate(durees), key=lambda paire: (-paire[1], paire[0])):
        charge, machine = heapq.heappop(tas)
        affectations[machine].append((indice, duree))
        heapq.heappush(tas, (charge + duree, machine))
    charges = [sum(t for _, t in machine) for machine in affectations]
    return affectations, charges


if __name__ == "__main__":
    print(ordonnancer([4, 3, 3, 2], 2))
