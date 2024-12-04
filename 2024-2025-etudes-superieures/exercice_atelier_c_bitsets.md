# Études supérieures · Révisions MPI · Ensembles de bits

**Année repère : 2024 · Langage : C**

## Consigne

Interroger un bit puis calculer l’union de deux ensembles sur 16 bits.

Compétence travaillée : Masques, décalages bornés et opérateurs bit à bit.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Ensembles de bits

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_bitsets -v
python3 demo_atelier_c_bitsets.py
```

Résultat de l’exemple :

```text
masque=15
```

Le [jeu d’exemple](exemple_atelier_c_bitsets.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_bitsets.c) · [Tests](test_atelier_c_bitsets.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
