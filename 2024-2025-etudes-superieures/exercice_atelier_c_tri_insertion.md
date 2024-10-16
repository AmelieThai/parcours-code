# Études supérieures · Révisions MPI · Tri par insertion

**Année repère : 2024 · Langage : C**

## Consigne

Trier par insertion puis compter les inversions initiales.

Compétence travaillée : Invariant de préfixe trié et inversions en O(n²).

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Tri par insertion

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_tri_insertion -v
python3 demo_atelier_c_tri_insertion.py
```

Résultat de l’exemple :

```text
inversions=3
```

Le [jeu d’exemple](exemple_atelier_c_tri_insertion.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_tri_insertion.c) · [Tests](test_atelier_c_tri_insertion.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
