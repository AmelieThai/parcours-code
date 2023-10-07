# PSI · Filtrer un signal exponentiellement

**Année repère : 2023 · Langage : Python**

## Consigne

Lisser une série puis ajuster le filtre à des temps irréguliers.

Compétence travaillée : Filtre récursif causal.

## Extension fonctionnelle

Coefficient variable selon l’intervalle temporel

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_filtre_exponentiel -v
python3 demo_atelier_filtre_exponentiel.py
```

Résultat de l’exemple :

```text
0.000000 1.264241
```

Le [jeu d’exemple](exemple_atelier_filtre_exponentiel.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_filtre_exponentiel.py) · [Tests](test_atelier_filtre_exponentiel.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
