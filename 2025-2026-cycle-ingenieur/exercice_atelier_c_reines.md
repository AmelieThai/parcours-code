# Cycle ingénieur · Problème des reines

**Année repère : 2026 · Langage : C**

## Consigne

Compter les placements de reines puis produire un premier placement valide.

Compétence travaillée : Retour arrière et occupation des colonnes/diagonales, n au plus 12.

## Extension fonctionnelle

Extension · Cycle ingénieur · Problème des reines

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_reines -v
python3 demo_atelier_c_reines.py
```

Résultat de l’exemple :

```text
1,3,0,2
```

Le [jeu d’exemple](exemple_atelier_c_reines.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_reines.c) · [Tests](test_atelier_c_reines.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
