# Lycée · Résumer une distribution

**Année repère : 2020 · Langage : Python**

## Consigne

Calculer la médiane puis un quantile interpolé.

Compétence travaillée : statistiques ordonnées.

## Extension fonctionnelle

Quantile par interpolation linéaire entre rangs

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_quantiles -v
python3 demo_atelier_quantiles.py
```

Résultat de l’exemple :

```text
4.0
```

Le [jeu d’exemple](exemple_atelier_quantiles.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_quantiles.py) · [Tests](test_atelier_quantiles.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
