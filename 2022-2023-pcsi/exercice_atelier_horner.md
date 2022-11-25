# PCSI · Évaluer un polynôme efficacement

**Année repère : 2022 · Langage : Python**

## Consigne

Évaluer des coefficients puis leur dérivée en un passage.

Compétence travaillée : Schéma de Horner.

## Extension fonctionnelle

Évaluation simultanée de la dérivée

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_horner -v
python3 demo_atelier_horner.py
```

Résultat de l’exemple :

```text
valeur=15.000000 derivee=11.000000
```

Le [jeu d’exemple](exemple_atelier_horner.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_horner.py) · [Tests](test_atelier_horner.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
