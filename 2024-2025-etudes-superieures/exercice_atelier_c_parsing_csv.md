# Études supérieures · Révisions MPI · Analyse CSV

**Année repère : 2025 · Langage : C**

## Consigne

Compter les champs d’une ligne CSV puis mesurer leurs longueurs décodées.

Compétence travaillée : Automate de parsing, guillemets doubles échappés et champs vides.

## Extension fonctionnelle

Extension · Études supérieures · Révisions MPI · Analyse CSV

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_c_parsing_csv -v
python3 demo_atelier_c_parsing_csv.py
```

Résultat de l’exemple :

```text
3,1,0
```

Le [jeu d’exemple](exemple_atelier_c_parsing_csv.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_c_parsing_csv.c) · [Tests](test_atelier_c_parsing_csv.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
