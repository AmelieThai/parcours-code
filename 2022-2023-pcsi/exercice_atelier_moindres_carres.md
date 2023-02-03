# PCSI · Ajuster une droite

**Année repère : 2023 · Langage : Python**

## Consigne

Déterminer une pente et une ordonnée à l’origine par moindres carrés.

Compétence travaillée : Régression linéaire.

## Extension fonctionnelle

Ajustement pondéré par précision des mesures

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_moindres_carres -v
python3 demo_atelier_moindres_carres.py
```

Résultat de l’exemple :

```text
a=1.000000 b=0.500000
```

Le [jeu d’exemple](exemple_atelier_moindres_carres.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_moindres_carres.py) · [Tests](test_atelier_moindres_carres.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
