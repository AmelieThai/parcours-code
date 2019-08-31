# Lycée · Explorer le chiffre de César

**Année repère : 2019 · Langage : Python**

## Consigne

Décaler les lettres ASCII puis lister les déchiffrements possibles.

Compétence travaillée : modulo et chaînes.

## Extension fonctionnelle

Exploration exhaustive des 26 clés de César

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_cesar -v
python3 demo_atelier_cesar.py
```

Résultat de l’exemple :

```text
Dc !
```

Le [jeu d’exemple](exemple_atelier_cesar.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_cesar.py) · [Tests](test_atelier_cesar.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
