# Études supérieures · Révisions MPI · Tri topologique

**Année repère : 2025 · Langage : C**

## Consigne

Ordonner un graphe acyclique puis calculer les niveaux de ses sommets.

Compétence travaillée : Algorithme de Kahn et profondeur des dépendances.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Tri topologique

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_tri_topologique -v
python3 demo_atelier_c_tri_topologique.py
```

Résultat de l’exemple :

```text
0,1,1,2
```

Le [jeu d’exemple](exemple_atelier_c_tri_topologique.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_tri_topologique.c) · [Tests](test_atelier_c_tri_topologique.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
