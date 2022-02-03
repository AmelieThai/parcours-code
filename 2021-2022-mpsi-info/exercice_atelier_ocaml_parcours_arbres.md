# MPSI info · Parcourir un arbre

**Année repère : 2022 · Langage : OCaml**

## Consigne

Construire un arbre équilibré puis lire son parcours infixe.

Compétence travaillée : Arbre binaire et parcours.

## Extension fonctionnelle

Parcours en largeur par file

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_ocaml_parcours_arbres -v
python3 demo_atelier_ocaml_parcours_arbres.py
```

Résultat de l’exemple :

```text
4 2 6 1 3 5 7
```

Le [jeu d’exemple](exemple_atelier_ocaml_parcours_arbres.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_ocaml_parcours_arbres.ml) · [Tests](test_atelier_ocaml_parcours_arbres.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
