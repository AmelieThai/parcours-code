# PSI · Signal bruité

**Année repère : 2024 · Langage : Python**

## Consigne

Ajouter un bruit gaussien reproductible puis mesurer un rapport signal-bruit.

Compétence travaillée : Générateur local, énergie et décibels.

## Extension fonctionnelle

Extension · PSI · Signal bruité

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_signal_bruite -v
python3 demo_atelier_signal_bruite.py
```

Résultat de l’exemple :

```text
3.0103
```

Le [jeu d’exemple](exemple_atelier_signal_bruite.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_signal_bruite.py) · [Tests](test_atelier_signal_bruite.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
