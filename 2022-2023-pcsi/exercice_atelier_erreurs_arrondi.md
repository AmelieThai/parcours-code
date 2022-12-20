# PCSI · Observer les erreurs d’arrondi

**Année repère : 2022 · Langage : Python**

## Consigne

Comparer accumulation directe et somme compensée de Neumaier.

Compétence travaillée : Arithmétique flottante.

## Extension fonctionnelle

Compensation des termes perdus

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_erreurs_arrondi -v
python3 demo_atelier_erreurs_arrondi.py
```

Résultat de l’exemple :

```text
1.000000
```

Le [jeu d’exemple](exemple_atelier_erreurs_arrondi.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_erreurs_arrondi.py) · [Tests](test_atelier_erreurs_arrondi.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
