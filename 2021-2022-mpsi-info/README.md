# MPSI, option informatique · 2021–2022

Rétrospective pédagogique **reconstruite le 8 décembre 2026** avec l’aide de Codex. Les dates désignent l’étape d’études confirmée ; les corrigés ont été préparés aujourd’hui et ne sont pas présentés comme des travaux originaux de l’établissement.

**Python 3.10 ou plus**, bibliothèque standard uniquement. Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour chaque exercice, lire la consigne, essayer sa propre solution puis comparer avec le corrigé et les tests. Les tests de chaque exercice peuvent être exécutés séparément dès que son code et son fichier de test sont présents.

## 1. Recherche dichotomique

**Consigne :** dans une liste déjà triée, retrouver le premier indice d'une valeur. Retourner `-1` si elle est absente. Éviter de parcourir toute la liste et gérer les doublons.

**Exemple :** `chercher_premiere([2, 4, 4, 8], 4)` donne `1` ; la recherche de `5` donne `-1`.

**Correction :** [dichotomie.py](dichotomie.py). L'intervalle de recherche est réduit de moitié à chaque tour. On calcule la première position qui pourrait contenir la cible, puis on vérifie sa présence. Coût en temps `O(log n)`, mémoire supplémentaire `O(1)`. La liste triée est une précondition ; la trier ou la valider à chaque recherche changerait le coût total.

**À prolonger :** renvoyer aussi la dernière occurrence et compter les répétitions.


**Test isolé :** `python3 -m unittest test_dichotomie -v`.

## 2. Tri fusion

**Consigne :** écrire un tri qui ne modifie pas sa liste d'entrée. Séparer la liste en deux, trier chaque partie, puis fusionner les résultats en conservant tous les doublons.

**Exemple :** `trier([7, -2, 4, 4, 1])` donne `[-2, 1, 4, 4, 7]`.

**Correction :** [tri_fusion.py](tri_fusion.py). La fusion est linéaire et la profondeur du découpage est logarithmique : coût `O(n log n)`. Cette version utilise des tranches et des listes temporaires ; son pic de mémoire auxiliaire est `O(n)`.

**À prolonger :** ajouter un paramètre `key` et vérifier la stabilité sur des objets qui ont la même clé.


**Test isolé :** `python3 -m unittest test_tri_fusion -v`.

## 3. Récursivité raisonnable

**Consigne :** calculer `base ** exposant` sans utiliser cet opérateur dans la solution. L'exposant est un entier positif ou nul. Éviter les multiplications répétées une par une et les appels récursifs dupliqués.

**Exemple :** `puissance(3, 13)` donne `1594323` ; `puissance(5, 0)` donne `1`.

**Correction :** [recursivite.py](recursivite.py). Calculer une seule fois la puissance pour la moitié de l'exposant, la multiplier par elle-même, puis corriger si l'exposant est impair. Il y a `O(log exposant)` appels et multiplications. Pour de très grands entiers, une multiplication n'a pas un coût constant ; cette borne compte les opérations arithmétiques.

**À prolonger :** proposer une version itérative, puis prendre en charge les exposants négatifs avec un contrat explicite pour la base nulle.


**Test isolé :** `python3 -m unittest test_recursivite -v`.

## 4. Observer la complexité

**Consigne :** comparer une recherche linéaire et une recherche dichotomique sur les mêmes données triées. Mesurer un nombre d'opérations pour plusieurs tailles plutôt qu'un temps isolé.

```sh
python3 complexite.py
```

**Correction :** [complexite.py](complexite.py). L'expérience cherche une valeur absente, supérieure au maximum. Elle compte une comparaison logique à trois voies par itération de dichotomie, et une comparaison d'égalité par élément visité en recherche linéaire. Pour `n = 16`, les comptes sont respectivement `16` et `5` ; pour `n = 4096`, `4096` et `13`.

Le modèle rend la tendance reproductible ; il ne mesure ni le temps exact, ni toutes les instructions Python. Une mesure de temps réelle doit utiliser plusieurs répétitions et considérer le coût de préparation des données.

**À prolonger :** ajouter des cibles présentes au début, au milieu et à la fin. Expliquer pourquoi un meilleur cas favorable ne remplace pas une analyse du pire cas.


**Test isolé :** `python3 -m unittest test_complexite -v`.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

Les huit exercices **OCaml** reprennent le langage étudié en option informatique de MPSI. Leurs tests nécessitent `ocamlc`.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2021-10-20 | [pile_parentheses.py](pile_parentheses.py) · [Tests](test_pile_parentheses.py) | Détecter les parenthèses, crochets et accolades mal appariés. — Pile et invariant |
| 2021-10-27 | [ocaml_listes.ml](ocaml_listes.ml) · [Tests](test_ocaml_listes.py) | Calculer la somme et la longueur d’une liste d’entiers. — Listes et récursivité terminale |
| 2021-11-03 | [ocaml_filtrage.ml](ocaml_filtrage.ml) · [Tests](test_ocaml_filtrage.py) | Conserver les entiers pairs sans modifier leur ordre. — Filtrage récursif et motif de liste |
| 2021-11-17 | [crible_eratosthene.py](crible_eratosthene.py) · [Tests](test_crible_eratosthene.py) | Énumérer les nombres premiers jusqu’à une borne incluse. — Crible et complexité |
| 2021-11-24 | [ocaml_recursivite.ml](ocaml_recursivite.ml) · [Tests](test_ocaml_recursivite.py) | Utiliser un accumulateur et borner le calcul Int64. — Récursivité terminale et débordement |
| 2021-12-01 | [ocaml_variantes.ml](ocaml_variantes.ml) · [Tests](test_ocaml_variantes.py) | Calculer aire et périmètre par filtrage de motifs. — Types algébriques et pattern matching |
| 2021-12-15 | [recherche_motif.py](recherche_motif.py) · [Tests](test_recherche_motif.py) | Retrouver toutes les occurrences, y compris celles qui se chevauchent. — Chaînes et recherche naïve |
| 2022-01-12 | [ocaml_arbres.ml](ocaml_arbres.ml) · [Tests](test_ocaml_arbres.py) | Calculer taille, hauteur et somme sur un arbre de forme quelconque. — Arbres et parcours récursif |
| 2022-01-19 | [arbres_binaires.py](arbres_binaires.py) · [Tests](test_arbres_binaires.py) | Insérer des clés numériques et lire les valeurs dans l’ordre. — Arbre binaire de recherche |
| 2022-02-23 | [ocaml_tri_fusion.ml](ocaml_tri_fusion.ml) · [Tests](test_ocaml_tri_fusion.py) | Découper une liste puis fusionner ses moitiés triées. — Diviser pour régner |
| 2022-03-16 | [programmation_dynamique.py](programmation_dynamique.py) · [Tests](test_programmation_dynamique.py) | Trouver le minimum de pièces pour une somme entière. — Sous-problèmes et optimalité |
| 2022-03-23 | [ocaml_recherche_bst.ml](ocaml_recherche_bst.ml) · [Tests](test_ocaml_recherche_bst.py) | Insérer des clés puis rechercher une valeur en conservant l’invariant d’ordre. — Arbre binaire de recherche |
| 2022-05-11 | [ocaml_programmation_dynamique.ml](ocaml_programmation_dynamique.ml) · [Tests](test_ocaml_programmation_dynamique.py) | Construire un tableau des sous-problèmes optimaux. — Programmation dynamique et option |
| 2022-05-18 | [parcours_profondeur.py](parcours_profondeur.py) · [Tests](test_parcours_profondeur.py) | Visiter une composante avec une pile en évitant les cycles. — Graphe et parcours DFS |

<!-- DENSE -->
## Ateliers à deux niveaux

Chaque fiche propose un socle, une extension, des tests et une démonstration reproductible.

| Année | Atelier | Langage | Extension |
| :--- | :--- | :--- | :--- |
| 2021 | [MPSI info · Transformer une liste](exercice_atelier_ocaml_l1_map.md) | OCaml | Transformation affine paramétrée |
| 2021 | [MPSI info · Replier une liste](exercice_atelier_ocaml_l2_fold.md) | OCaml | Calcul simultané du minimum et du maximum |
| 2021 | [MPSI info · Partitionner une liste](exercice_atelier_ocaml_l3_partition.md) | OCaml | Partition selon un pivot numérique |
| 2021 | [MPSI info · Associer deux listes](exercice_atelier_ocaml_l4_zip.md) | OCaml | Produit scalaire de deux vecteurs |
| 2021 | [MPSI info · Construire des ensembles](exercice_atelier_ocaml_l5_ensembles.md) | OCaml | Intersection par fusion ordonnée |
| 2021 | [MPSI info · Compter les occurrences](exercice_atelier_ocaml_l6_multiensembles.md) | OCaml | Addition des multiplicités de deux listes |
| 2021 | [MPSI info · Évaluer un arbre d’expression](exercice_atelier_ocaml_l7_expressions.md) | OCaml | Repliage des constantes et comptage des opérations |
| 2021 | [MPSI info · Composer des calculs optionnels](exercice_atelier_ocaml_l8_options.md) | OCaml | Composition avec une racine réelle optionnelle |
| 2021 | [MPSI info · Utiliser une pile persistante](exercice_atelier_ocaml_l9_pile.md) | OCaml | Vérification de parenthèses par pile |
| 2021 | [MPSI info · Modéliser une file FIFO](exercice_atelier_ocaml_l10_file.md) | OCaml | File à deux listes et vidage ordonné |
| 2022 | [MPSI info · Parcourir un arbre](exercice_atelier_ocaml_parcours_arbres.md) | OCaml | Parcours en largeur par file |
| 2022 | [MPSI info · Rééquilibrer un arbre](exercice_atelier_ocaml_equilibrage_arbre.md) | OCaml | Reconstruction équilibrée depuis le parcours trié |
| 2022 | [MPSI info · Extraire des minima avec un tas](exercice_atelier_ocaml_heap.md) | OCaml | Construction et extractions répétées d’un tas min |
| 2022 | [MPSI info · Organiser une file de priorité](exercice_atelier_ocaml_files_priorite.md) | OCaml | Fusion de deux files déjà triées |
| 2022 | [MPSI info · Explorer un graphe orienté](exercice_atelier_ocaml_graphes.md) | OCaml | Distance minimale dans un graphe non pondéré |
| 2022 | [MPSI info · Comparer deux séquences](exercice_atelier_ocaml_lcs.md) | OCaml | Reconstruction d’une sous-séquence optimale |
