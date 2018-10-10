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
