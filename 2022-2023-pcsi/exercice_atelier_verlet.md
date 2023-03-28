# PCSI · Intégrer une trajectoire avec Verlet

**Année repère : 2023 · Langage : Python**

## Consigne

Intégrer un mouvement à accélération constante puis un oscillateur.

Compétence travaillée : Intégration temporelle.

## Extension fonctionnelle

Velocity Verlet pour une force harmonique

Les tests couvrent la première implémentation, puis l’extension et ses cas limites. Les commentaires du code détaillent les contrats d’entrée et les limites du modèle.

## Utilisation

Depuis ce dossier :

```sh
python3 -m unittest test_atelier_verlet -v
python3 demo_atelier_verlet.py
```

Résultat de l’exemple :

```text
x=0.500000 v=-0.750000
```

Le [jeu d’exemple](exemple_atelier_verlet.json) permet de modifier les arguments et le résultat attendu. Le lanceur compile les sources OCaml et C dans un répertoire temporaire. [Code](atelier_verlet.py) · [Tests](test_atelier_verlet.py).

Cet exercice et son historique sont une rétrospective préparée le 8 décembre 2026 avec l’aide de Codex ; les dates sont des repères pédagogiques.
