# PCSI · Extrapoler une quadrature de Romberg

**Année repère : 2023 · Langage : Python**

## Consigne

Affiner des trapèzes puis éliminer les premiers termes d’erreur.

Compétence travaillée : Extrapolation de Richardson.

## Extension fonctionnelle

Table triangulaire de Romberg

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_integration_romberg -v
python3 demo_atelier_integration_romberg.py
```

Résultat de l’exemple :

```text
0.333333
```

Le [jeu d’exemple](exemple_atelier_integration_romberg.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_integration_romberg.py) · [Tests](test_atelier_integration_romberg.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
