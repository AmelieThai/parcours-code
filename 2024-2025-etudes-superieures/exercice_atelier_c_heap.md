# Études supérieures · Révisions MPI · Tas minimum

**Année repère : 2025 · Langage : C**

## Consigne

Maintenir le minimum dans un tas puis extraire tous les éléments en ordre.

Compétence travaillée : Tas binaire, remontée, descente et tri en O(n log n).

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Tas minimum

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_heap -v
python3 demo_atelier_c_heap.py
```

Résultat de l’exemple :

```text
-2,3,4,4
```

Le [jeu d’exemple](exemple_atelier_c_heap.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_heap.c) · [Tests](test_atelier_c_heap.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
