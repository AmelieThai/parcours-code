# Cycle ingénieur · Union-find

**Année repère : 2026 · Langage : C**

## Consigne

Fusionner des ensembles disjoints puis afficher les représentants comprimés.

Compétence travaillée : Union par taille, compression de chemin et partition de sommets.

## Extension fonctionnelle

Extension · Cycle ingénieur · Union-find

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_union_find -v
python3 demo_atelier_c_union_find.py
```

Résultat de l’exemple :

```text
0,0,2,2
```

Le [jeu d’exemple](exemple_atelier_c_union_find.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_union_find.c) · [Tests](test_atelier_c_union_find.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
