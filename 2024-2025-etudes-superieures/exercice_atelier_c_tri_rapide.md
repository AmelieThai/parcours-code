# Études supérieures · Révisions MPI · Tri rapide

**Année repère : 2024 · Langage : C**

## Consigne

Trier par partition puis sélectionner le k-ième élément sans trier entièrement.

Compétence travaillée : Partition, récursion et quickselect ; pire cas quadratique.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Tri rapide

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_tri_rapide -v
python3 demo_atelier_c_tri_rapide.py
```

Résultat de l’exemple :

```text
valeur=3
```

Le [jeu d’exemple](exemple_atelier_c_tri_rapide.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_tri_rapide.c) · [Tests](test_atelier_c_tri_rapide.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
