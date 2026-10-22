# Échange US · Kalman scalaire

**Année repère : 2026 · Langage : Python**

## Consigne

Corriger une estimation scalaire puis filtrer une suite avec bruit de processus.

Compétence travaillée : Gain de Kalman et propagation de variance.

## Extension fonctionnelle

Extension · Échange US · Kalman scalaire

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_filtre_kalman -v
python3 demo_atelier_filtre_kalman.py
```

Résultat de l’exemple :

```text
[(0.5, 0.5), (0.666667, 0.333333)]
```

Le [jeu d’exemple](exemple_atelier_filtre_kalman.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_filtre_kalman.py) · [Tests](test_atelier_filtre_kalman.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
