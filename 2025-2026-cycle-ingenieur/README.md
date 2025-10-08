# Cycle ingénieur · 2025–2026

Rétrospective pédagogique **reconstruite le 8 décembre 2026** avec l’aide de Codex. Les dates désignent l’étape d’études confirmée ; les corrigés ont été préparés aujourd’hui et ne sont pas présentés comme des travaux originaux de l’établissement.

**Python 3.10 ou plus**, bibliothèque standard uniquement. Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour chaque exercice, lire la consigne, essayer sa propre solution puis comparer avec le corrigé et les tests. Les tests de chaque exercice peuvent être exécutés séparément dès que son code et son fichier de test sont présents.

## 1. Graphes et parcours en largeur

**Consigne :** représenter un réseau par un dictionnaire de listes de voisins. Trouver un chemin avec le moins d'arêtes entre deux sommets, même en présence de cycles.

**Exemple :** avec `A → B → D → E` et `A → C → E`, obtenir `['A', 'C', 'E']`.

**Correction :** [graphes.py](graphes.py). Une file `deque` explore les sommets par distance croissante. Le dictionnaire des parents sert à éviter les revisites et à reconstruire le chemin. Coût `O(V + E)` et mémoire `O(V)` pour un graphe à `V` sommets et `E` arêtes. Les arêtes sont orientées : une liaison bidirectionnelle doit être inscrite dans les deux sens.

**À prolonger :** calculer les distances à tous les sommets. Pour des arêtes pondérées, étudier Dijkstra ; BFS ne garantit alors plus le coût minimal.


**Test isolé :** `python3 -m unittest test_graphes -v`.

## 2. Trouver un meilleur chemin — `dijkstra.py`

**Consigne.** Calculer les distances depuis un sommet en utilisant un tas de priorité. Refuser les poids négatifs ; laisser les sommets inaccessibles à l'infini.

**Exemple.** Dans `{'A': {'B': 9, 'C': 1}, 'C': {'B': 2}}`, la distance de A à B vaut 3 en passant par C.

**À comprendre.** Une ancienne entrée du tas peut devenir obsolète et doit être ignorée. Avec cette implémentation par entrées multiples, le coût est O((V + E) log(V + E)) et la mémoire peut atteindre O(V + E). Le graphe est orienté ; ajouter les arcs inverses pour un réseau non orienté. La fonction retourne des distances, pas les itinéraires.

**Prolongement.** Mémoriser les prédécesseurs pour reconstruire les chemins et étudier pourquoi les poids négatifs nécessitent une autre méthode.


**Test isolé :** `python3 -m unittest test_dijkstra -v`.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2025-10-15 | [union_find.py](union_find.py) · [Tests](test_union_find.py) | Construire une structure union-find et maintenir le nombre de composantes. — Compression de chemin et union par rang |
| 2025-11-19 | [kruskal.py](kruskal.py) · [Tests](test_kruskal.py) | Sélectionner les arêtes de poids minimal sans créer de cycle. — Kruskal et optimisation combinatoire |
| 2025-12-10 | [flot_maximal.py](flot_maximal.py) · [Tests](test_flot_maximal.py) | Augmenter le flot dans un réseau résiduel jusqu’à saturation. — Edmonds-Karp et capacités résiduelles |
| 2026-01-21 | [descente_gradient.py](descente_gradient.py) · [Tests](test_descente_gradient.py) | Approcher un point stationnaire et signaler la non-convergence. — Gradient, pas fixe et critère d’arrêt |
| 2026-03-18 | [monte_carlo_pi.py](monte_carlo_pi.py) · [Tests](test_monte_carlo_pi.py) | Estimer une aire par simulation avec un générateur local reproductible. — Monte-Carlo et erreur statistique |
| 2026-05-20 | [ordonnancement_machines.py](ordonnancement_machines.py) · [Tests](test_ordonnancement_machines.py) | Répartir des tâches sur des machines avec une heuristique de charge. — Ordonnancement et limite d’une heuristique |

<!-- DENSE -->
## Ateliers à deux niveaux

Chaque fiche propose un socle, une extension, des tests et une démonstration reproductible.

| Année | Atelier | Langage | Extension |
| :--- | :--- | :--- | :--- |
| 2025 | [Cycle ingénieur · Bellman-Ford](exercice_atelier_c_bellman_ford.md) | C | Extension · Cycle ingénieur · Bellman-Ford |
| 2025 | [Cycle ingénieur · Floyd-Warshall](exercice_atelier_c_floyd_warshall.md) | C | Extension · Cycle ingénieur · Floyd-Warshall |
| 2025 | [Cycle ingénieur · Arbre couvrant par Prim](exercice_atelier_c_prim.md) | C | Extension · Cycle ingénieur · Arbre couvrant par Prim |
| 2025 | [Cycle ingénieur · Sac à dos 0/1](exercice_atelier_c_knapsack.md) | C | Extension · Cycle ingénieur · Sac à dos 0/1 |
| 2026 | [Cycle ingénieur · Union-find](exercice_atelier_c_union_find.md) | C | Extension · Cycle ingénieur · Union-find |
| 2026 | [Cycle ingénieur · Kruskal en C](exercice_atelier_c_kruskal.md) | C | Extension · Cycle ingénieur · Kruskal en C |
| 2026 | [Cycle ingénieur · Réseau résiduel](exercice_atelier_c_graphe_residuel.md) | C | Extension · Cycle ingénieur · Réseau résiduel |
| 2026 | [Cycle ingénieur · Sous-ensembles par retour arrière](exercice_atelier_c_backtracking.md) | C | Extension · Cycle ingénieur · Sous-ensembles par retour arrière |
| 2026 | [Cycle ingénieur · Problème des reines](exercice_atelier_c_reines.md) | C | Extension · Cycle ingénieur · Problème des reines |
| 2026 | [Cycle ingénieur · Codage de Huffman](exercice_atelier_c_huffman.md) | C | Extension · Cycle ingénieur · Codage de Huffman |
