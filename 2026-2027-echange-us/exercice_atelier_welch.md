# Échange US · Spectre de Welch

**Année repère : 2026 · Langage : Python**

## Consigne

Construire un périodogramme puis moyenner des segments recouvrants.

Compétence travaillée : Densité spectrale bilatérale et compromis de segmentation.

## Extension fonctionnelle

Extension · Échange US · Spectre de Welch

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_welch -v
python3 demo_atelier_welch.py
```

Résultat de l’exemple :

```text
[0.0, 0.0, 1.0, 0.0]
```

Le [jeu d’exemple](exemple_atelier_welch.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_welch.py) · [Tests](test_atelier_welch.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
