# PSI · Circuit RLC

**Année repère : 2024 · Langage : Python**

## Consigne

Calculer la dynamique et l’énergie d’un circuit RLC série, puis simuler par RK4.

Compétence travaillée : Système différentiel du premier ordre et convergence du pas.

## Extension fonctionnelle

Extension · PSI · Circuit RLC

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_circuit_rlc -v
python3 demo_atelier_circuit_rlc.py
```

Résultat de l’exemple :

```text
0.540302
```

Le [jeu d’exemple](exemple_atelier_circuit_rlc.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_circuit_rlc.py) · [Tests](test_atelier_circuit_rlc.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
