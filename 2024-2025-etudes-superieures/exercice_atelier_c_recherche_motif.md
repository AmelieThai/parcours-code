# Études supérieures · Révisions MPI · Motifs de texte

**Année repère : 2024 · Langage : C**

## Consigne

Chercher la première occurrence puis compter les occurrences chevauchantes.

Compétence travaillée : Parcours de chaînes bornées et convention du motif vide.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Motifs de texte

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_recherche_motif -v
python3 demo_atelier_c_recherche_motif.py
```

Résultat de l’exemple :

```text
occurrences=3
```

Le [jeu d’exemple](exemple_atelier_c_recherche_motif.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_recherche_motif.c) · [Tests](test_atelier_c_recherche_motif.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
