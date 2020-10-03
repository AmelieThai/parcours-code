# Lycée · Lire des données JSON

**Année repère : 2020 · Langage : Python**

## Consigne

Charger un objet JSON puis valider un registre de notes.

Compétence travaillée : fichiers et schéma.

## Extension fonctionnelle

Validation d’élèves uniques et de notes bornées

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_lecture_json -v
python3 demo_atelier_lecture_json.py
```

Résultat de l’exemple :

```text
{'nom': 'Amélie'}
```

Le [jeu d’exemple](exemple_atelier_lecture_json.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_lecture_json.py) · [Tests](test_atelier_lecture_json.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
