# MPSI info · Replier une liste

**Année repère : 2021 · Langage : OCaml**

## Consigne

Accumuler une somme puis des bornes avec un pliage.

Compétence travaillée : Fold et accumulateur.

## Extension fonctionnelle

Calcul simultané du minimum et du maximum

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_ocaml_l2_fold -v
python3 demo_atelier_ocaml_l2_fold.py
```

Résultat de l’exemple :

```text
min=-3 max=8
```

Le [jeu d’exemple](exemple_atelier_ocaml_l2_fold.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_ocaml_l2_fold.ml) · [Tests](test_atelier_ocaml_l2_fold.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
