# PCSI · Résoudre avec la méthode de la sécante

**Année repère : 2022 · Langage : Python**

## Consigne

Approcher une racine avec deux points puis sécuriser un encadrement.

Compétence travaillée : Racine et convergence.

## Extension fonctionnelle

Sécante bornée avec repli par dichotomie

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_secante -v
python3 demo_atelier_secante.py
```

Résultat de l’exemple :

```text
1.414214
```

Le [jeu d’exemple](exemple_atelier_secante.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_secante.py) · [Tests](test_atelier_secante.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
