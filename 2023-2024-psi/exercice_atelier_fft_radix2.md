# PSI · Calculer une FFT radix 2

**Année repère : 2023 · Langage : Python**

## Consigne

Décomposer une transformée discrète puis construire son inverse.

Compétence travaillée : Cooley-Tukey récursif.

## Extension fonctionnelle

Transformée inverse par conjugaison

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_fft_radix2 -v
python3 demo_atelier_fft_radix2.py
```

Résultat de l’exemple :

```text
1.000000,0.000000 0.000000,0.000000 0.000000,0.000000 0.000000,0.000000
```

Le [jeu d’exemple](exemple_atelier_fft_radix2.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_fft_radix2.py) · [Tests](test_atelier_fft_radix2.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
