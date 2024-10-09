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
