# Parcours code · 2018 → 2026 ✦

**Rétrospective pédagogique reconstituée le 8 décembre 2026 avec l’aide de Codex.** Les dates d’auteur des commits représentent les étapes d’études ci-dessous. Les exercices ont été préparés pour cette rétrospective ; ces dates ne prétendent pas dater leur rédaction initiale. Les dates d’enregistrement Git restent celles de la reconstruction.

21 exercices et mini-projets en Python, avec consignes, exemples et tests. Lire une consigne, proposer sa propre solution, puis comparer au corrigé : le dépôt sert d’atelier d’apprentissage.

## Les étapes

| Années d’études | Étape | Contenu |
| :--- | :--- | :--- |
| 2018–2021 | [Lycée](2018-2021-lycee/) | Calculs, fonctions, listes, recherche, statistiques, fichiers |
| 2021–2022 | [MPSI, option info](2021-2022-mpsi-info/) | Dichotomie, tri fusion, récursivité, complexité |
| 2022–2023 | [PCSI](2022-2023-pcsi/) | Systèmes linéaires et intégration numérique |
| 2023–2024 | [PSI](2023-2024-psi/) | Filtrage de signal et simulation probabiliste |
| 2024–2025 | [Études supérieures](2024-2025-etudes-superieures/) | SQLite, requêtes paramétrées, conception d’un inventaire |
| 2025–2026 | [Cycle ingénieur](2025-2026-cycle-ingenieur/) | Graphes, parcours en largeur et plus courts chemins |
| 2026–2027, jusqu’au 8 décembre 2026 | [Échange aux États-Unis](2026-2027-echange-us/) | Signal, simulation mécanique et art génératif |

La chronologie a été confirmée pour cette rétrospective. Les exercices sont des propositions adaptées aux niveaux, pas des sujets officiels de ces établissements. Les références ECE 116, ECE 148N et VIS 147 ont été communiquées ; l’université et les intitulés exacts restent à préciser, ainsi qu’une référence MAE.

## Exécuter les tests

Python 3.10 ou plus récent, bibliothèque standard uniquement :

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
