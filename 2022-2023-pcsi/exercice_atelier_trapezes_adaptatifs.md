# PCSI · Raffiner une quadrature

**Année repère : 2022 · Langage : Python**

## Consigne

Approcher une intégrale par trapèzes puis raffinement contrôlé.

Compétence travaillée : Quadrature et estimation d’erreur.

## Extension fonctionnelle

Arrêt adaptatif par estimation de Richardson

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_trapezes_adaptatifs -v
python3 demo_atelier_trapezes_adaptatifs.py
```

Résultat de l’exemple :

```text
0.333333
```

Le [jeu d’exemple](exemple_atelier_trapezes_adaptatifs.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_trapezes_adaptatifs.py) · [Tests](test_atelier_trapezes_adaptatifs.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
