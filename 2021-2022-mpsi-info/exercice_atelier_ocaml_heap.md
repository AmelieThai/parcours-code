# MPSI info · Extraire des minima avec un tas

**Année repère : 2022 · Langage : OCaml**

## Consigne

Rechercher un minimum puis trier avec un tas binaire.

Compétence travaillée : Tas et invariant parent-enfant.

## Extension fonctionnelle

Construction et extractions répétées d’un tas min

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_ocaml_heap -v
python3 demo_atelier_ocaml_heap.py
```

Résultat de l’exemple :

```text
-2 3 3 4
```

Le [jeu d’exemple](exemple_atelier_ocaml_heap.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_ocaml_heap.ml) · [Tests](test_atelier_ocaml_heap.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
