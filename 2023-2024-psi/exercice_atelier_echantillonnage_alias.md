# PSI · Comprendre le repliement spectral

**Année repère : 2023 · Langage : Python**

## Consigne

Échantillonner un cosinus puis identifier sa fréquence repliée.

Compétence travaillée : Échantillonnage et Nyquist.

## Extension fonctionnelle

Réduction dans la bande de Nyquist

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_echantillonnage_alias -v
python3 demo_atelier_echantillonnage_alias.py
```

Résultat de l’exemple :

```text
1.000000
```

Le [jeu d’exemple](exemple_atelier_echantillonnage_alias.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_echantillonnage_alias.py) · [Tests](test_atelier_echantillonnage_alias.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
