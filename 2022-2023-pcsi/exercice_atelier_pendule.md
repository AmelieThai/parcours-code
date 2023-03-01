# PCSI · Comparer deux modèles de pendule

**Année repère : 2023 · Langage : Python**

## Consigne

Calculer l’accélération angulaire linéarisée puis non linéaire.

Compétence travaillée : Modélisation physique.

## Extension fonctionnelle

Prise en compte du sinus de l’angle

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_pendule -v
python3 demo_atelier_pendule.py
```

Résultat de l’exemple :

```text
-9.810000
```

Le [jeu d’exemple](exemple_atelier_pendule.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_pendule.py) · [Tests](test_atelier_pendule.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
