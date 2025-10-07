# Cycle ingénieur · Bellman-Ford

**Année repère : 2025 · Langage : C**

## Consigne

Calculer des distances avec poids négatifs puis diagnostiquer les cycles négatifs accessibles.

Compétence travaillée : Relaxations répétées, accessibilité et limite des chemins minimaux.

## Extension fonctionnelle

Extension · Cycle ingénieur · Bellman-Ford

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_bellman_ford -v
python3 demo_atelier_c_bellman_ford.py
```

Résultat de l’exemple :

```text
cycle=1
```

Le [jeu d’exemple](exemple_atelier_c_bellman_ford.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_bellman_ford.c) · [Tests](test_atelier_c_bellman_ford.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
