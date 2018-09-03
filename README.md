# Parcours code · 2018 → 2026 ✦

**Rétrospective pédagogique reconstituée le 8 décembre 2026 avec l’aide de Codex.** Les dates d’auteur des commits représentent les étapes d’études ci-dessous. Les exercices ont été préparés pour cette rétrospective ; ces dates ne prétendent pas dater leur rédaction initiale. Les dates d’enregistrement Git restent celles de la reconstruction.

**181 exercices et mini-projets en Python, OCaml et C**, avec consignes, exemples et tests, répartis dans **902 commits** sur chaque année de 2018 à 2026. Lire une consigne, proposer sa propre solution, puis comparer au corrigé : le dépôt sert d’atelier d’apprentissage. [Parcourir l’index complet des exercices](INDEX.md).

## Les étapes

| Années d’études | Étape | Contenu |
| :--- | :--- | :--- |
| 2018–2021 | [Lycée — 57 exercices](2018-2021-lycee/) | Calculs, suites, nombres premiers, probabilités, recherche, fichiers et CSV |
| 2021–2022 | [MPSI, option info — 34 exercices](2021-2022-mpsi-info/) | OCaml et Python : listes, variantes, tris, récursivité, complexité, piles, arbres et programmation dynamique |
| 2022–2023 | [PCSI — 18 exercices](2022-2023-pcsi/) | Systèmes linéaires, Newton, interpolation, dérivation, intégration et équations différentielles |
| 2023–2024 | [PSI — 16 exercices](2023-2024-psi/) | Filtrage, convolution, corrélation, circuit RC, diffusion et simulation |
| 2024–2025 | [Études supérieures et révisions MPI — 28 exercices](2024-2025-etudes-superieures/) | Gestion et SQL en Python ; C11, pointeurs, mémoire, listes et graphes pour les concours en candidat libre |
| 2025–2026 | [Cycle ingénieur — 18 exercices](2025-2026-cycle-ingenieur/) | Graphes, arbres couvrants, flots, optimisation et ordonnancement |
| 2026–2027, jusqu’au 8 décembre 2026 | [Échange aux États-Unis — 10 mini-projets](2026-2027-echange-us/) | DFT, filtre FIR, oscillateur, commande PID, SVG et courbes de Bézier |

La chronologie a été confirmée pour cette rétrospective. Les exercices sont des propositions adaptées aux niveaux, pas des sujets officiels de ces établissements. Les références ECE 116, ECE 148N et VIS 147 ont été communiquées ; l’université et les intitulés exacts restent à préciser, ainsi qu’une référence MAE.

**Langages du parcours :** OCaml étudié en prépa ; C travaillé pendant l’école de commerce pour réviser le programme MPI et préparer les concours en candidat libre. Les exercices Python complètent ce parcours par des outils de calcul, d’algorithmique et de gestion.

## Exécuter les tests

Prérequis : **Python 3.10+**, **OCaml (`ocamlc`)** et un **compilateur C11 (`cc`)**. Aucune bibliothèque Python externe. Les tests OCaml et C compilent les programmes dans des répertoires temporaires ; ils signalent une erreur si le compilateur manque.

Depuis la racine :

```bash
python3 run_tests.py
```

Sous Windows : `py -3 run_tests.py`. Chaque dossier fournit ses commandes de démonstration. Pour tester une étape seule, par exemple :

```bash
cd 2022-2023-pcsi
python3 -m unittest discover -v
```

## Travailler progressivement

- [ ] Résoudre les exercices du lycée sans consulter les corrigés.
- [ ] Expliquer les invariants et les coûts des algorithmes de MPSI.
- [ ] Étudier les erreurs numériques des exercices de PCSI.
- [ ] Comparer des paramètres de filtre et des graines de simulation en PSI.
- [ ] Étendre l’inventaire et enregistrer ses données en SQLite.
- [ ] Reconstruire les itinéraires dans un graphe pondéré.
- [ ] Adapter un mini-projet d’échange à un syllabus effectivement suivi.

Les évolutions à venir peuvent être documentées par des solutions personnelles, des tests supplémentaires et des projets. [Détails de la reconstruction et index des commits](RETROSPECTIVE.md).




<!-- DENSE -->
## Une progression détaillée

Les 90 nouveaux ateliers sont développés en neuf étapes : socle, tests de référence, limites, extension fonctionnelle, tests de l’extension, cas limites, exemple reproductible, démonstration exécutable et documentation. Les commits représentent ces changements concrets, avec une date d’auteur pédagogique et une date réelle de reconstruction conservée.

Le dépôt contient 127 exercices Python, 24 exercices OCaml et 30 exercices C. [Index complet](INDEX.md).
