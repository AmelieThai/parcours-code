# Études supérieures · 2024–2025

Rétrospective pédagogique **reconstruite le 8 décembre 2026** avec l’aide de Codex. Les dates désignent l’étape d’études confirmée ; les corrigés ont été préparés aujourd’hui et ne sont pas présentés comme des travaux originaux de l’établissement.

**Python 3.10 ou plus**, bibliothèque standard uniquement. Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour chaque exercice, lire la consigne, essayer sa propre solution puis comparer avec le corrigé et les tests. Les tests de chaque exercice peuvent être exécutés séparément dès que son code et son fichier de test sont présents.

## 1. SQLite et requêtes paramétrées

**Consigne :** créer une petite bibliothèque : ajouter un livre, marquer un livre comme lu et rechercher les livres d'un auteur. Les apostrophes et le texte ressemblant à du SQL doivent rester de simples valeurs.

```sh
python3 base_donnees.py
```

**Correction :** [base_donnees.py](base_donnees.py). La démonstration utilise une base en mémoire, sans créer de fichier. Les `?` passent les valeurs séparément du SQL. `with connexion:` regroupe les écritures dans une transaction ; il ne ferme pas la connexion, fermée explicitement par le programme.

**Exemple :** ajouter un livre de `O'Neil` fonctionne sans échappement manuel. Chercher l'auteur `"' OR 1=1 --"` ne renvoie pas toute la table.

**À prolonger :** utiliser un fichier SQLite local, ajouter un index sur `auteur`, puis un filtre sur l'état de lecture. Les paramètres remplacent des valeurs, pas des noms de colonnes.

**Test isolé :** `python3 -m unittest test_base_donnees -v`.

## 2. Modéliser un inventaire — `inventaire.py`

**Consigne.** Créer un article immuable avec `dataclass`, puis un inventaire permettant ajout, retrait et calcul de la valeur. Empêcher les stocks négatifs et les références ambiguës.

**Exemple.** Trois bobines à 1 990 centimes, puis le retrait d'une bobine : quantité restante 2 et valeur 3 980 centimes.

**À comprendre.** Les prix sont des entiers en centimes pour éviter les erreurs d'arrondi monétaires. Les invariants sont vérifiés avant mutation ; chaque inventaire possède ses propres dictionnaires. Le modèle est en mémoire, sans persistance ni garantie de concurrence. Il représente des quantités entières et une seule devise implicite.

**Prolongement.** Ajouter la sérialisation JSON, un journal des mouvements puis des transactions SQLite.

**Test isolé :** `python3 -m unittest test_inventaire -v`.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

Les huit exercices **C11** correspondent à des **révisions du programme MPI pendant les études supérieures, en préparation des concours en candidat libre**. Ils ne sont pas présentés comme des cours de l’école de commerce. Leurs tests nécessitent un compilateur `cc`.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2024-10-16 | [budget_projet.py](budget_projet.py) · [Tests](test_budget_projet.py) | Totaliser les coûts en centimes et identifier un dépassement. — Modèle de coûts et arithmétique entière |
| 2024-10-23 | [c_tableaux.c](c_tableaux.c) · [Tests](test_c_tableaux.py) | Parcourir un tableau pour calculer somme, minimum et maximum. — Tableaux, taille et bornes numériques |
| 2024-11-06 | [c_pointeurs.c](c_pointeurs.c) · [Tests](test_c_pointeurs.py) | Échanger deux valeurs par passage d’adresses. — Adresses, déréférencement et effets de bord |
| 2024-11-20 | [gestion_commandes.py](gestion_commandes.py) · [Tests](test_gestion_commandes.py) | Appliquer une commande seulement si chaque ligne est disponible. — Invariants et absence de mutation partielle |
| 2024-11-27 | [c_listes_chainees.c](c_listes_chainees.c) · [Tests](test_c_listes_chainees.py) | Construire une liste par insertion en tête puis libérer chaque maillon. — Allocation dynamique, chaînage et libération |
| 2024-12-04 | [c_dichotomie.c](c_dichotomie.c) · [Tests](test_c_dichotomie.py) | Retrouver la première occurrence dans un tableau trié. — Invariant, intervalle semi-ouvert et complexité |
| 2024-12-11 | [indicateurs_vente.py](indicateurs_vente.py) · [Tests](test_indicateurs_vente.py) | Calculer le chiffre d’affaires et le panier moyen à un grain explicite. — Agrégation et moyenne exacte |
| 2025-01-15 | [c_pile.c](c_pile.c) · [Tests](test_c_pile.py) | Empiler et dépiler avec une capacité extensible. — Pile LIFO, realloc et gestion des erreurs |
| 2025-01-22 | [jointures_sql.py](jointures_sql.py) · [Tests](test_jointures_sql.py) | Agréger des commandes tout en conservant les clients sans commande. — SQLite, LEFT JOIN, agrégation et intégrité référentielle |
| 2025-02-26 | [c_table_hachage.c](c_table_hachage.c) · [Tests](test_c_table_hachage.py) | Gérer un ensemble d’entiers avec collisions par sondage linéaire. — Adressage ouvert, collisions et doublons |
| 2025-03-19 | [analyse_stock.py](analyse_stock.py) · [Tests](test_analyse_stock.py) | Calculer un seuil et la quantité manquante dans un modèle déterministe. — Délai, stock de sécurité et arrondi supérieur |
| 2025-03-26 | [c_parcours_graphe.c](c_parcours_graphe.c) · [Tests](test_c_parcours_graphe.py) | Calculer les distances d’un graphe non orienté à partir d’une source. — File FIFO, BFS et sommets inaccessibles |
| 2025-05-14 | [c_dijkstra.c](c_dijkstra.c) · [Tests](test_c_dijkstra.py) | Calculer les distances d’un graphe orienté à poids non négatifs. — Relaxation, sélection gloutonne et infini |
| 2025-05-21 | [planification_taches.py](planification_taches.py) · [Tests](test_planification_taches.py) | Ordonner les tâches en respectant les prérequis et détecter un cycle. — Tri topologique et dépendances |

<!-- DENSE -->
## Ateliers à deux niveaux

Chaque fiche propose un socle, une extension, des tests et une démonstration reproductible.

| Année | Atelier | Langage | Extension |
| :--- | :--- | :--- | :--- |
| 2024 | [Études supérieures · Révisions MPI · Matrices](exercice_atelier_c_matrices.md) | C | Extension · Études supérieures · Révisions MPI · Matrices |
| 2024 | [Études supérieures · Révisions MPI · Tri par insertion](exercice_atelier_c_tri_insertion.md) | C | Extension · Études supérieures · Révisions MPI · Tri par insertion |
| 2024 | [Études supérieures · Révisions MPI · Tri rapide](exercice_atelier_c_tri_rapide.md) | C | Extension · Études supérieures · Révisions MPI · Tri rapide |
| 2024 | [Études supérieures · Révisions MPI · Motifs de texte](exercice_atelier_c_recherche_motif.md) | C | Extension · Études supérieures · Révisions MPI · Motifs de texte |
| 2024 | [Études supérieures · Révisions MPI · Ensembles de bits](exercice_atelier_c_bitsets.md) | C | Extension · Études supérieures · Révisions MPI · Ensembles de bits |
| 2024 | [Études supérieures · Révisions MPI · File circulaire](exercice_atelier_c_files_circulaires.md) | C | Extension · Études supérieures · Révisions MPI · File circulaire |
| 2025 | [Études supérieures · Révisions MPI · Arbre de recherche](exercice_atelier_c_arbres_bst.md) | C | Extension · Études supérieures · Révisions MPI · Arbre de recherche |
| 2025 | [Études supérieures · Révisions MPI · Tas minimum](exercice_atelier_c_heap.md) | C | Extension · Études supérieures · Révisions MPI · Tas minimum |
| 2025 | [Études supérieures · Révisions MPI · Tri topologique](exercice_atelier_c_tri_topologique.md) | C | Extension · Études supérieures · Révisions MPI · Tri topologique |
| 2025 | [Études supérieures · Révisions MPI · Composantes connexes](exercice_atelier_c_composantes_connexes.md) | C | Extension · Études supérieures · Révisions MPI · Composantes connexes |
| 2025 | [Études supérieures · Révisions MPI · Fichiers binaires](exercice_atelier_c_fichiers_binaires.md) | C | Extension · Études supérieures · Révisions MPI · Fichiers binaires |
| 2025 | [Études supérieures · Révisions MPI · Analyse CSV](exercice_atelier_c_parsing_csv.md) | C | Extension · Études supérieures · Révisions MPI · Analyse CSV |
