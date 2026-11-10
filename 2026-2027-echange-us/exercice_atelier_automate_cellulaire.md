# Échange US · Automate cellulaire

**Année repère : 2026 · Langage : Python**

## Consigne

Calculer une génération d’automate élémentaire puis construire son historique.

Compétence travaillée : Règles locales binaires et conditions périodiques.

## Extension fonctionnelle

Extension · Échange US · Automate cellulaire

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_automate_cellulaire -v
python3 demo_atelier_automate_cellulaire.py
```

Résultat de l’exemple :

```text
[[0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 0, 0, 0, 1]]
```

Le [jeu d’exemple](exemple_atelier_automate_cellulaire.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_automate_cellulaire.py) · [Tests](test_atelier_automate_cellulaire.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
