# MPSI info · Évaluer un arbre d’expression

**Année repère : 2021 · Langage : OCaml**

## Consigne

Lire une expression préfixe entière et l’évaluer.

Compétence travaillée : Type récursif et interprétation.

## Extension fonctionnelle

Repliage des constantes et comptage des opérations

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_ocaml_l7_expressions -v
python3 demo_atelier_ocaml_l7_expressions.py
```

Résultat de l’exemple :

```text
valeur=14 avant=2 apres=0
```

Le [jeu d’exemple](exemple_atelier_ocaml_l7_expressions.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_ocaml_l7_expressions.ml) · [Tests](test_atelier_ocaml_l7_expressions.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
