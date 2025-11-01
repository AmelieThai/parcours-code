# Cycle ingénieur · Floyd-Warshall

**Année repère : 2025 · Langage : C**

## Consigne

Calculer les distances toutes paires puis le diamètre orienté d’un réseau fortement connexe.

Compétence travaillée : Programmation dynamique O(V³), infini et détection des cycles négatifs.

## Extension fonctionnelle

Extension · Cycle ingénieur · Floyd-Warshall

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_floyd_warshall -v
python3 demo_atelier_c_floyd_warshall.py
```

Résultat de l’exemple :

```text
diametre=3
```

Le [jeu d’exemple](exemple_atelier_c_floyd_warshall.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_floyd_warshall.c) · [Tests](test_atelier_c_floyd_warshall.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
