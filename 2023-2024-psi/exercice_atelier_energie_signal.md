# PSI · Quantifier un signal discret

**Année repère : 2023 · Langage : Python**

## Consigne

Calculer l’énergie discrète puis sa moyenne quadratique.

Compétence travaillée : Énergie et RMS.

## Extension fonctionnelle

Valeur efficace et invariance au signe

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_energie_signal -v
python3 demo_atelier_energie_signal.py
```

Résultat de l’exemple :

```text
3.000000
```

Le [jeu d’exemple](exemple_atelier_energie_signal.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_energie_signal.py) · [Tests](test_atelier_energie_signal.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
