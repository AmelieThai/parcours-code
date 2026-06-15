# Cycle ingénieur · Codage de Huffman

**Année repère : 2026 · Langage : C**

## Consigne

Calculer le coût pondéré minimal puis les longueurs des codes de chaque symbole.

Compétence travaillée : Fusion gloutonne, arbre de préfixes ; un symbole unique reçoit une longueur nulle.

## Extension fonctionnelle

Extension · Cycle ingénieur · Codage de Huffman

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_huffman -v
python3 demo_atelier_c_huffman.py
```

Résultat de l’exemple :

```text
4,4,3,3,3,1
```

Le [jeu d’exemple](exemple_atelier_c_huffman.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_huffman.c) · [Tests](test_atelier_c_huffman.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
