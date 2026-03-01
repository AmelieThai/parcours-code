# Cycle ingénieur · Kruskal en C

**Année repère : 2026 · Langage : C**

## Consigne

Calculer le coût d’un arbre couvrant puis lister ses arêtes retenues.

Compétence travaillée : Tri d’arêtes O(E log E), union-find et gestion des doublons.

## Extension fonctionnelle

Extension · Cycle ingénieur · Kruskal en C

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_kruskal -v
python3 demo_atelier_c_kruskal.py
```

Résultat de l’exemple :

```text
0:1:1,1:2:2
```

Le [jeu d’exemple](exemple_atelier_c_kruskal.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_kruskal.c) · [Tests](test_atelier_c_kruskal.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
