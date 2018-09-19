# Lycée · 2018–2021

Rétrospective pédagogique **reconstruite le 8 décembre 2026** avec l’aide de Codex. Les dates désignent l’étape d’études confirmée ; les corrigés ont été préparés aujourd’hui et ne sont pas présentés comme des travaux originaux de l’établissement.

**Python 3.10 ou plus**, bibliothèque standard uniquement. Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour chaque exercice, lire la consigne, essayer sa propre solution puis comparer avec le corrigé et les tests. Les tests de chaque exercice peuvent être exécutés séparément dès que son code et son fichier de test sont présents.

## 1. Calculs : passer du HT au TTC — seconde

**Consigne.** Écrire `prix_ttc(prix_ht, taux_tva=20.0)`. Le taux est un
pourcentage : à 20 %, multiplier par `1.20`, et non par `20`. Renvoyer le prix
arrondi à deux décimales. Refuser un prix ou un taux négatif avec `ValueError`.
Les entrées sont des nombres réels finis.

**Exemples.** `prix_ttc(12.5)` donne `15.0` ; `prix_ttc(19.99, 5.5)` donne
`21.09`. Prix et taux nuls sont autorisés.

**Correction :** [`calculs.py`](calculs.py). Elle utilise l'expression
`prix_ht * (1 + taux_tva / 100)`, puis `round(..., 2)`. L'arrondi binaire de
Python convient à cet exercice ; ce n'est pas un moteur de comptabilité.

```sh
python3 calculs.py
```


**Test isolé :** `python3 -m unittest test_calculs -v`.

## 2. Fonctions et conditions : un billet — seconde

**Consigne.** Écrire `tarif_billet(age)` pour une billetterie fictive : gratuit
de 0 à 5 ans, 7 € de 6 à 17 ans, 12 € à partir de 18 ans. Refuser un âge
négatif ou non entier avec `ValueError`.

**Exemples.** `tarif_billet(5)` donne `0` ; `tarif_billet(6)` donne `7` ;
`tarif_billet(18)` donne `12`.

**Correction :** [`fonctions.py`](fonctions.py). Les conditions sont examinées
de la tranche la plus jeune à la plus âgée. Une fonction renvoie une valeur
avec `return` ; l'affichage de démonstration reste séparé.

```sh
python3 fonctions.py
```


**Test isolé :** `python3 -m unittest test_fonctions -v`.

## 3. Listes : relever des notes — première

**Consigne.** Écrire `relever_notes(notes, bonus)` qui crée une **nouvelle**
liste. Ajouter le même bonus à chaque note sans dépasser 20. Le bonus doit être
positif ou nul et chaque note initiale doit être comprise entre 0 et 20 ; sinon
lever `ValueError`. Les entrées numériques sont finies.

**Exemple.** `relever_notes([8, 12.5, 19], 2)` donne `[10, 14.5, 20]`. La liste
de départ reste `[8, 12.5, 19]`. Une liste vide donne une nouvelle liste vide.

**Correction :** [`listes.py`](listes.py). Une boucle construit le résultat avec
`append` ; `min(20, note + bonus)` impose le plafond.

```sh
python3 listes.py
```


**Test isolé :** `python3 -m unittest test_listes -v`.

## 4. Recherche : trouver la première occurrence — première

**Consigne.** Écrire `premier_indice(valeurs, cible)` sans `list.index` ni test
d'appartenance. Renvoyer l'indice de la première valeur égale à la cible, ou
`-1` si la cible est absente. Les indices commencent à zéro.

**Exemples.** `premier_indice([4, 9, 2, 9], 9)` donne `1` ;
`premier_indice([], 9)` donne `-1`.

**Correction :** [`recherche.py`](recherche.py). `enumerate` fournit l'indice et
la valeur. Le retour immédiat garantit la première occurrence. Au pire, la
fonction examine les `n` éléments : son temps est linéaire, noté `O(n)`.

```sh
python3 recherche.py
```


**Test isolé :** `python3 -m unittest test_recherche -v`.

## 5. Statistiques : moyenne et médiane — première / terminale

**Consigne.** Écrire `resume(valeurs)` qui renvoie un dictionnaire contenant
`effectif`, `minimum`, `maximum`, `moyenne` et `mediane`. Ne pas modifier la liste
initiale. Refuser la liste vide avec `ValueError`. Les valeurs sont des nombres
réels finis. Ne pas arrondir les résultats dans la fonction.

**Exemples.** Pour `[16, 4, 12, 8]`, l'effectif vaut 4, les extrêmes 4 et 16,
la moyenne et la médiane valent 10. Pour `[100, 1, 2]`, la médiane vaut 2 et la
moyenne vaut environ 34,33 : elles ne représentent pas la même chose.

**Correction :** [`statistiques.py`](statistiques.py). Trier une copie avec
`sorted`. Pour un effectif impair, prendre la valeur centrale ; pour un
effectif pair, prendre la moyenne des deux valeurs centrales.

```sh
python3 statistiques.py
```


**Test isolé :** `python3 -m unittest test_statistiques -v`.

## 6. Fichiers : lire une série de mesures — terminale

**Consigne.** Écrire `lire_mesures(chemin)` qui lit un fichier UTF-8 contenant
un nombre par ligne. Ignorer les lignes vides et les espaces de début ou de
fin. Utiliser le **point** comme séparateur décimal. Renvoyer une liste de
`float`, ou `[]` pour un fichier vide. Si une ligne n'est pas convertible,
lever `ValueError` en indiquant son numéro réel, lignes vides comprises.
Un fichier absent doit laisser remonter `FileNotFoundError`.

**Exemple.** Le fichier [`mesures.txt`](mesures.txt) contient quatre mesures
et une ligne vide ; sa lecture donne `[12.5, 8.0, 16.5, 11.0]`.

**Correction :** [`fichiers.py`](fichiers.py). `with open(...)` ferme le fichier
même en cas d'erreur. `strip` retire les espaces, puis `float` convertit le
texte. La conversion est entourée d'un `try/except` qui précise la ligne.

```sh
python3 fichiers.py
```

**Prolongement.** Depuis ce dossier, combiner les deux derniers
exercices pour afficher les statistiques du fichier fourni :

```sh
python3 -c 'from fichiers import lire_mesures; from statistiques import resume; print(resume(lire_mesures("mesures.txt")))'
```

Le résultat attendu a un effectif de 4, une moyenne de 12 et une médiane de
11,75.

**Test isolé :** `python3 -m unittest test_fichiers -v`.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2018-09-19 | [conversions_temperature.py](conversions_temperature.py) · [Tests](test_conversions_temperature.py) | Appliquer deux transformations affines inverses. — calculs et fonctions |
| 2018-09-26 | [durees.py](durees.py) · [Tests](test_durees.py) | Transformer des secondes en heures, minutes et secondes. — division euclidienne |
| 2018-10-24 | [geometrie.py](geometrie.py) · [Tests](test_geometrie.py) | Calculer une aire et une diagonale en contrôlant les longueurs. — fonctions mathématiques |
| 2018-11-14 | [monnaie_centimes.py](monnaie_centimes.py) · [Tests](test_monnaie_centimes.py) | Distribuer un montant entier sans perte d’arrondi. — quotient et reste |
| 2018-12-05 | [tables_multiplication.py](tables_multiplication.py) · [Tests](test_tables_multiplication.py) | Produire les facteurs et produits sur un intervalle inclusif. — boucles |
| 2018-12-19 | [parite.py](parite.py) · [Tests](test_parite.py) | Séparer une séquence d’entiers en préservant l’ordre. — conditions et listes |
| 2019-01-23 | [pgcd.py](pgcd.py) · [Tests](test_pgcd.py) | Appliquer l’algorithme d’Euclide à des entiers signés. — algorithme itératif |
| 2019-03-20 | [nombres_premiers.py](nombres_premiers.py) · [Tests](test_nombres_premiers.py) | Tester les diviseurs jusqu’à la racine carrée. — divisibilité |
| 2019-05-22 | [decomposition_entiers.py](decomposition_entiers.py) · [Tests](test_decomposition_entiers.py) | Décomposer un entier positif en facteurs premiers. — boucles imbriquées |
| 2019-09-18 | [suites_arithmetiques.py](suites_arithmetiques.py) · [Tests](test_suites_arithmetiques.py) | Construire les premiers termes à partir du terme initial et de la raison. — suites et listes |
| 2019-10-23 | [suites_geometriques.py](suites_geometriques.py) · [Tests](test_suites_geometriques.py) | Construire une suite par multiplications successives. — suites et récurrence |
| 2019-12-11 | [frequences_mots.py](frequences_mots.py) · [Tests](test_frequences_mots.py) | Normaliser la casse et compter les occurrences de mots Unicode. — chaînes et dictionnaires |
| 2020-01-22 | [palindromes.py](palindromes.py) · [Tests](test_palindromes.py) | Comparer un texte normalisé à son écriture inversée. — chaînes et normalisation |
| 2020-03-18 | [conversion_bases.py](conversion_bases.py) · [Tests](test_conversion_bases.py) | Convertir un entier en base 2 à 36 par divisions successives. — numération |
| 2020-05-20 | [probabilites_des.py](probabilites_des.py) · [Tests](test_probabilites_des.py) | Combiner exactement les probabilités avec des fractions. — probabilités finies |
| 2020-09-23 | [regression_affine.py](regression_affine.py) · [Tests](test_regression_affine.py) | Calculer les coefficients des moindres carrés et vérifier les résidus. — statistiques et modélisation |
| 2020-10-21 | [echantillonnage_aleatoire.py](echantillonnage_aleatoire.py) · [Tests](test_echantillonnage_aleatoire.py) | Utiliser une graine locale pour un tirage reproductible. — simulation et reproductibilité |
| 2020-12-09 | [lecture_csv.py](lecture_csv.py) · [Tests](test_lecture_csv.py) | Extraire une colonne numérique et signaler les données incorrectes. — fichiers structurés |
| 2021-01-20 | [bisection_equation.py](bisection_equation.py) · [Tests](test_bisection_equation.py) | Encadrer une racine continue puis réduire l’intervalle. — Approximation de racines |
| 2021-03-17 | [simulation_marche.py](simulation_marche.py) · [Tests](test_simulation_marche.py) | Produire une trajectoire à pas ±1 avec une graine reproductible. — Probabilités et simulation |
| 2021-05-19 | [integrale_monte_carlo.py](integrale_monte_carlo.py) · [Tests](test_integrale_monte_carlo.py) | Moyenner des échantillons uniformes pour approcher une aire. — Moyenne et Monte-Carlo |

<!-- DENSE -->
## Ateliers à deux niveaux

Chaque fiche propose un socle, une extension, des tests et une démonstration reproductible.

| Année | Atelier | Langage | Extension |
| :--- | :--- | :--- | :--- |
| 2018 | [Lycée · Convertir des longueurs](exercice_atelier_unite_longueur.md) | Python | Conversion directe entre unités |
| 2018 | [Lycée · Lire une horloge](exercice_atelier_horloge.md) | Python | Écart entre deux heures avec passage de minuit |
| 2018 | [Lycée · Étudier un rectangle](exercice_atelier_rectangle.md) | Python | Diagonale par Pythagore |
| 2018 | [Lycée · Mesurer un triangle](exercice_atelier_triangle.md) | Python | Aire par la formule de Héron |
| 2018 | [Lycée · Appliquer des remises](exercice_atelier_remises.md) | Python | Remises successives avec arrondi à chaque étape |
| 2018 | [Lycée · Pondérer des notes](exercice_atelier_notes_ponderees.md) | Python | Note cible pour une future évaluation |
| 2018 | [Lycée · Tester la divisibilité](exercice_atelier_divisibilite.md) | Python | Divisibilité simultanée avec validation complète |
| 2018 | [Lycée · Manipuler des chiffres décimaux](exercice_atelier_chiffres.md) | Python | Détection des nombres d’Armstrong |
| 2018 | [Lycée · Planifier un stockage](exercice_atelier_capacite_disque.md) | Python | Placement séquentiel de fichiers de tailles variables |
| 2018 | [Lycée · Construire des sommes par boucle](exercice_atelier_boucles_sommes.md) | Python | Somme de termes géométriques par itération |
| 2019 | [Lycée · Réduire des fractions](exercice_atelier_fractions.md) | Python | Addition de fractions avec réduction canonique |
| 2019 | [Lycée · Manipuler des polynômes](exercice_atelier_polynomes.md) | Python | Dérivée formelle d’une liste de coefficients |
| 2019 | [Lycée · Compter des choix](exercice_atelier_combinaisons.md) | Python | Coefficient binomial par produit multiplicatif |
| 2019 | [Lycée · Explorer les diviseurs](exercice_atelier_diviseurs.md) | Python | Nombre parfait par somme des diviseurs propres |
| 2019 | [Lycée · Explorer une suite de Collatz](exercice_atelier_collatz.md) | Python | Trajectoire avec limite explicite d’itérations |
| 2019 | [Lycée · Regrouper des anagrammes](exercice_atelier_anagrammes.md) | Python | Groupes d’anagrammes conservant les formes originales |
| 2019 | [Lycée · Explorer le chiffre de César](exercice_atelier_cesar.md) | Python | Exploration exhaustive des 26 clés de César |
| 2019 | [Lycée · Compresser par répétitions](exercice_atelier_compressions_rle.md) | Python | Décompression contrôlée de groupes RLE |
| 2019 | [Lycée · Analyser une grille de morpion](exercice_atelier_grille_morpion.md) | Python | Recherche de coups gagnants sans modifier la grille |
| 2019 | [Lycée · Manipuler des matrices](exercice_atelier_matrices.md) | Python | Produit matriciel avec contrôle des dimensions |
| 2020 | [Lycée · Construire un histogramme](exercice_atelier_histogrammes.md) | Python | Densités normalisées pour classes de largeurs différentes |
| 2020 | [Lycée · Résumer une distribution](exercice_atelier_quantiles.md) | Python | Quantile par interpolation linéaire entre rangs |
| 2020 | [Lycée · Échantillonner par strates](exercice_atelier_echantillons_stratifies.md) | Python | Tirage sans remise par strate avec graine locale |
| 2020 | [Lycée · Calculer des tirages d’urne](exercice_atelier_urnes.md) | Python | Distribution exacte du nombre de boules rouges |
| 2020 | [Lycée · Calculer avec des dates](exercice_atelier_calcul_dates.md) | Python | Durée signée entre deux dates ISO |
| 2020 | [Lycée · Modéliser un trajet uniforme](exercice_atelier_trajet_uniforme.md) | Python | Instant et position de rencontre de deux mobiles |
| 2020 | [Lycée · Étudier une chute libre](exercice_atelier_chute_libre.md) | Python | Trajectoire échantillonnée avec point d’impact exact |
| 2020 | [Lycée · Lire des données JSON](exercice_atelier_lecture_json.md) | Python | Validation d’élèves uniques et de notes bornées |
| 2020 | [Lycée · Écrire un tableau CSV](exercice_atelier_ecriture_csv.md) | Python | Lecture validée et moyenne des mesures exportées |
| 2020 | [Lycée · Valider une série de notes](exercice_atelier_validation_donnees.md) | Python | Rapport de nettoyage préservant l’emplacement des rejets |
