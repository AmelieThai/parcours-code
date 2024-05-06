# PSI · Masse et ressort

**Année repère : 2024 · Langage : Python**

## Consigne

Évaluer un oscillateur mécanique puis intégrer sa trajectoire par Verlet.

Compétence travaillée : Force de rappel, énergie et stabilité d’un intégrateur explicite.

## Extension fonctionnelle

Extension · PSI · Masse et ressort

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_systeme_masse_ressort -v
python3 demo_atelier_systeme_masse_ressort.py
```

Résultat de l’exemple :

```text
0.540299
```

Le [jeu d’exemple](exemple_atelier_systeme_masse_ressort.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_systeme_masse_ressort.py) · [Tests](test_atelier_systeme_masse_ressort.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
