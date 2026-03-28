# Cycle ingénieur · Réseau résiduel

**Année repère : 2026 · Langage : C**

## Consigne

Construire un réseau de capacités puis augmenter le flot sur un arc.

Compétence travaillée : Capacité inverse et primitive d’augmentation ; pas un solveur de flot complet.

## Extension fonctionnelle

Extension · Cycle ingénieur · Réseau résiduel

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_graphe_residuel -v
python3 demo_atelier_c_graphe_residuel.py
```

Résultat de l’exemple :

```text
0,2
3,0
```

Le [jeu d’exemple](exemple_atelier_c_graphe_residuel.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_graphe_residuel.c) · [Tests](test_atelier_c_graphe_residuel.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
