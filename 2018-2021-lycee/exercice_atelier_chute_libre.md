# Lycée · Étudier une chute libre

**Année repère : 2020 · Langage : Python**

## Consigne

Calculer un temps de chute puis échantillonner la trajectoire jusqu’au sol.

Compétence travaillée : modélisation physique.

## Extension fonctionnelle

Trajectoire échantillonnée avec point d’impact exact

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_chute_libre -v
python3 demo_atelier_chute_libre.py
```

Résultat de l’exemple :

```text
2.0
```

Le [jeu d’exemple](exemple_atelier_chute_libre.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_chute_libre.py) · [Tests](test_atelier_chute_libre.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
