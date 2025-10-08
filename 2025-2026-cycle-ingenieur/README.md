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
