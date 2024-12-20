# Études supérieures · Révisions MPI · File circulaire

**Année repère : 2024 · Langage : C**

## Consigne

Enfiler des valeurs puis effectuer des rotations par défilement et réinsertion.

Compétence travaillée : File FIFO, indices modulo et capacité bornée.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · File circulaire

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_files_circulaires -v
python3 demo_atelier_c_files_circulaires.py
```

Résultat de l’exemple :

```text
3,1,2
```

Le [jeu d’exemple](exemple_atelier_c_files_circulaires.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_files_circulaires.c) · [Tests](test_atelier_c_files_circulaires.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
