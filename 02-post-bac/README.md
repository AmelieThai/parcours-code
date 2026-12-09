# Après le bac · Algorithmique et données

Six exercices progressifs et leurs corrections exécutables. Ce module est une proposition d'entraînement : il ne décrit pas un programme officiel ni des travaux réalisés par une personne dans le passé.

**Prérequis :** Python 3.10 ou plus récent, fonctions, boucles, listes et dictionnaires. Aucune dépendance externe.

## Mode d'emploi

Depuis ce dossier, lancer une correction puis les tests :

```sh
python3 dichotomie.py
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour apprendre, lire la consigne, écrire sa propre solution dans un fichier séparé, essayer les cas limites, puis comparer avec la correction. Les tests vérifient des propriétés utiles, mais ne prouvent pas à eux seuls qu'un programme est toujours correct.

## 1. Recherche dichotomique

**Consigne :** dans une liste déjà triée, retrouver le premier indice d'une valeur. Retourner `-1` si elle est absente. Éviter de parcourir toute la liste et gérer les doublons.

**Exemple :** `chercher_premiere([2, 4, 4, 8], 4)` donne `1` ; la recherche de `5` donne `-1`.

**Correction :** [dichotomie.py](dichotomie.py). L'intervalle de recherche est réduit de moitié à chaque tour. On calcule la première position qui pourrait contenir la cible, puis on vérifie sa présence. Coût en temps `O(log n)`, mémoire supplémentaire `O(1)`. La liste triée est une précondition ; la trier ou la valider à chaque recherche changerait le coût total.

**À prolonger :** renvoyer aussi la dernière occurrence et compter les répétitions.

## 2. Tri fusion

**Consigne :** écrire un tri qui ne modifie pas sa liste d'entrée. Séparer la liste en deux, trier chaque partie, puis fusionner les résultats en conservant tous les doublons.

**Exemple :** `trier([7, -2, 4, 4, 1])` donne `[-2, 1, 4, 4, 7]`.

**Correction :** [tri_fusion.py](tri_fusion.py). La fusion est linéaire et la profondeur du découpage est logarithmique : coût `O(n log n)`. Cette version utilise des tranches et des listes temporaires ; son pic de mémoire auxiliaire est `O(n)`.

**À prolonger :** ajouter un paramètre `key` et vérifier la stabilité sur des objets qui ont la même clé.

## 3. Récursivité raisonnable

**Consigne :** calculer `base ** exposant` sans utiliser cet opérateur dans la solution. L'exposant est un entier positif ou nul. Éviter les multiplications répétées une par une et les appels récursifs dupliqués.

**Exemple :** `puissance(3, 13)` donne `1594323` ; `puissance(5, 0)` donne `1`.

**Correction :** [recursivite.py](recursivite.py). Calculer une seule fois la puissance pour la moitié de l'exposant, la multiplier par elle-même, puis corriger si l'exposant est impair. Il y a `O(log exposant)` appels et multiplications. Pour de très grands entiers, une multiplication n'a pas un coût constant ; cette borne compte les opérations arithmétiques.

**À prolonger :** proposer une version itérative, puis prendre en charge les exposants négatifs avec un contrat explicite pour la base nulle.

## 4. Observer la complexité

**Consigne :** comparer une recherche linéaire et une recherche dichotomique sur les mêmes données triées. Mesurer un nombre d'opérations pour plusieurs tailles plutôt qu'un temps isolé.

```sh
python3 complexite.py
```

**Correction :** [complexite.py](complexite.py). L'expérience cherche une valeur absente, supérieure au maximum. Elle compte une comparaison logique à trois voies par itération de dichotomie, et une comparaison d'égalité par élément visité en recherche linéaire. Pour `n = 16`, les comptes sont respectivement `16` et `5` ; pour `n = 4096`, `4096` et `13`.

Le modèle rend la tendance reproductible ; il ne mesure ni le temps exact, ni toutes les instructions Python. Une mesure de temps réelle doit utiliser plusieurs répétitions et considérer le coût de préparation des données.

**À prolonger :** ajouter des cibles présentes au début, au milieu et à la fin. Expliquer pourquoi un meilleur cas favorable ne remplace pas une analyse du pire cas.

## 5. Graphes et parcours en largeur

**Consigne :** représenter un réseau par un dictionnaire de listes de voisins. Trouver un chemin avec le moins d'arêtes entre deux sommets, même en présence de cycles.

**Exemple :** avec `A → B → D → E` et `A → C → E`, obtenir `['A', 'C', 'E']`.

**Correction :** [graphes.py](graphes.py). Une file `deque` explore les sommets par distance croissante. Le dictionnaire des parents sert à éviter les revisites et à reconstruire le chemin. Coût `O(V + E)` et mémoire `O(V)` pour un graphe à `V` sommets et `E` arêtes. Les arêtes sont orientées : une liaison bidirectionnelle doit être inscrite dans les deux sens.

**À prolonger :** calculer les distances à tous les sommets. Pour des arêtes pondérées, étudier Dijkstra ; BFS ne garantit alors plus le coût minimal.

## 6. SQLite et requêtes paramétrées

**Consigne :** créer une petite bibliothèque : ajouter un livre, marquer un livre comme lu et rechercher les livres d'un auteur. Les apostrophes et le texte ressemblant à du SQL doivent rester de simples valeurs.

```sh
python3 base_donnees.py
```

**Correction :** [base_donnees.py](base_donnees.py). La démonstration utilise une base en mémoire, sans créer de fichier. Les `?` passent les valeurs séparément du SQL. `with connexion:` regroupe les écritures dans une transaction ; il ne ferme pas la connexion, fermée explicitement par le programme.

**Exemple :** ajouter un livre de `O'Neil` fonctionne sans échappement manuel. Chercher l'auteur `"' OR 1=1 --"` ne renvoie pas toute la table.

**À prolonger :** utiliser un fichier SQLite local, ajouter un index sur `auteur`, puis un filtre sur l'état de lecture. Les paramètres remplacent des valeurs, pas des noms de colonnes.

## Vérification

[test_exercices.py](test_exercices.py) couvre les listes vides, les doublons, l'absence d'une cible, la conservation de l'entrée, les contrats d'arguments, les cycles et chemins impossibles, les transactions simples et les chaînes ressemblant à une injection SQL.
