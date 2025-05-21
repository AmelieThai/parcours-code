"""Consigne : ordonner des tâches selon leurs prérequis par tri topologique.

Exemple : ordonner({'livrer':['tester'],'tester':['coder'],'coder':[]})
donne ['coder','tester','livrer']. Un cycle ou un prérequis absent est refusé.
Les égalités sont tranchées par ordre alphabétique des noms de tâches.
"""
import heapq


def ordonner(prerequis):
    if any(not isinstance(t, str) or not t for t in prerequis):
        raise ValueError("Chaque tâche doit avoir un nom non vide.")
    dependances = {t: set(p) for t, p in prerequis.items()}
    if any(p not in dependances for valeurs in dependances.values() for p in valeurs):
        raise ValueError("Un prérequis ne correspond à aucune tâche.")
    suivants = {t: [] for t in dependances}
    indegres = {t: len(p) for t, p in dependances.items()}
    for tache, parents in dependances.items():
        for parent in parents:
            suivants[parent].append(tache)
    disponibles = [t for t, n in indegres.items() if n == 0]
    heapq.heapify(disponibles)
    resultat = []
    while disponibles:
        tache = heapq.heappop(disponibles)
        resultat.append(tache)
        for suivant in suivants[tache]:
            indegres[suivant] -= 1
            if indegres[suivant] == 0:
                heapq.heappush(disponibles, suivant)
    if len(resultat) != len(dependances):
        raise ValueError("Le graphe de dépendances contient un cycle.")
    return resultat


if __name__ == "__main__":
    print(ordonner({"livrer": ["tester"], "tester": ["coder"], "coder": []}))
