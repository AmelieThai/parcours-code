# Études supérieures · Révisions MPI · Fichiers binaires

**Année repère : 2025 · Langage : C**

## Consigne

Écrire des entiers signés 32 bits little-endian puis relire le format portable.

Compétence travaillée : Entrées-sorties binaires, taille de bloc et libération des fichiers.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Fichiers binaires

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_fichiers_binaires -v
python3 demo_atelier_c_fichiers_binaires.py
```

Résultat de l’exemple :

```text
ecrits=2
```

Le [jeu d’exemple](exemple_atelier_c_fichiers_binaires.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_fichiers_binaires.c) · [Tests](test_atelier_c_fichiers_binaires.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
