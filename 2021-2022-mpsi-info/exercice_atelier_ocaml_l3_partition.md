# MPSI info · Partitionner une liste

**Année repère : 2021 · Langage : OCaml**

## Consigne

Séparer une liste en conservant l’ordre dans chaque groupe.

Compétence travaillée : Partition stable.

## Extension fonctionnelle

Partition selon un pivot numérique

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_ocaml_l3_partition -v
python3 demo_atelier_ocaml_l3_partition.py
```

Résultat de l’exemple :

```text
inferieurs=1 2;autres=4 3
```

Le [jeu d’exemple](exemple_atelier_ocaml_l3_partition.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_ocaml_l3_partition.ml) · [Tests](test_atelier_ocaml_l3_partition.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
