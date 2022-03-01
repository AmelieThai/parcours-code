# MPSI info · Rééquilibrer un arbre

**Année repère : 2022 · Langage : OCaml**

## Consigne

Mesurer la hauteur d’un arbre de recherche construit par insertions.

Compétence travaillée : Hauteur et arbre dégénéré.

## Extension fonctionnelle

Reconstruction équilibrée depuis le parcours trié

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_ocaml_equilibrage_arbre -v
python3 demo_atelier_ocaml_equilibrage_arbre.py
```

Résultat de l’exemple :

```text
avant=5 apres=3
```

Le [jeu d’exemple](exemple_atelier_ocaml_equilibrage_arbre.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_ocaml_equilibrage_arbre.ml) · [Tests](test_atelier_ocaml_equilibrage_arbre.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
