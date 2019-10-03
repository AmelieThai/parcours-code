# Lycée · Compresser par répétitions

**Année repère : 2019 · Langage : Python**

## Consigne

Encoder les groupes de caractères puis décoder des séries validées.

Compétence travaillée : parcours de chaînes.

## Extension fonctionnelle

Décompression contrôlée de groupes RLE

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_compressions_rle -v
python3 demo_atelier_compressions_rle.py
```

Résultat de l’exemple :

```text
[('a', 3), ('b', 2)]
```

Le [jeu d’exemple](exemple_atelier_compressions_rle.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_compressions_rle.py) · [Tests](test_atelier_compressions_rle.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
