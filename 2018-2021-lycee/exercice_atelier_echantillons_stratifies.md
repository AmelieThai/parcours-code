# Lycée · Échantillonner par strates

**Année repère : 2020 · Langage : Python**

## Consigne

Attribuer des quotas proportionnels puis tirer dans chaque strate.

Compétence travaillée : proportionnalité et simulation.

## Extension fonctionnelle

Tirage sans remise par strate avec graine locale

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_echantillons_stratifies -v
python3 demo_atelier_echantillons_stratifies.py
```

Résultat de l’exemple :

```text
{'A': 3, 'B': 2}
```

Le [jeu d’exemple](exemple_atelier_echantillons_stratifies.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_echantillons_stratifies.py) · [Tests](test_atelier_echantillons_stratifies.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
