# PSI · 2023–2024

Rétrospective pédagogique **reconstruite le 8 décembre 2026** avec l’aide de Codex. Les dates désignent l’étape d’études confirmée ; les corrigés ont été préparés aujourd’hui et ne sont pas présentés comme des travaux originaux de l’établissement.

**Python 3.10 ou plus**, bibliothèque standard uniquement. Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour chaque exercice, lire la consigne, essayer sa propre solution puis comparer avec le corrigé et les tests. Les tests de chaque exercice peuvent être exécutés séparément dès que son code et son fichier de test sont présents.

## 1. Lisser un signal — `filtrage.py`

**Consigne.** Écrire une moyenne glissante de taille `k` en conservant une somme courante et une file. Retourner seulement les fenêtres complètes.

**Exemple.** `moyenne_glissante([1, 2, 3, 4, 5], 3)` retourne `[2.0, 3.0, 4.0]`.

**À comprendre.** Le coût est O(N), la fenêtre utilise O(k) mémoire et la sortie O(N). Chaque valeur correspond au dernier instant de sa fenêtre : le lissage introduit un retard et atténue aussi certaines variations du signal. Les erreurs d'arrondi peuvent s'accumuler sur des séries extrêmement longues.

**Prolongement.** Comparer le filtre à une moyenne exponentielle sur une impulsion et sur un signal bruité.


**Test isolé :** `python3 -m unittest test_filtrage -v`.

## 2. Simuler une expérience aléatoire — `simulation.py`

**Consigne.** Simuler `n` essais indépendants de Bernoulli avec probabilité `p`, puis retourner le nombre de succès et la fréquence. Utiliser un générateur local initialisé par une graine.

**Exemple.** `simuler_succes(0.3, 10000, graine=42)` produit une expérience reproductible dont la fréquence est proche de 0,3.

**À comprendre.** Une graine fixe facilite les comparaisons et les tests ; elle ne garantit pas une estimation précise. L'erreur aléatoire typique décroît en `1/sqrt(n)`. Le modèle suppose des essais indépendants de même probabilité. Le générateur convient à la simulation, pas à la cryptographie.

**Prolongement.** Répéter l'expérience avec plusieurs graines et étudier la dispersion des fréquences.


**Test isolé :** `python3 -m unittest test_simulation -v`.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2023-10-18 | [correlation.py](correlation.py) · [Tests](test_correlation.py) | Centrer deux séries puis calculer le coefficient de Pearson. — Corrélation de signaux |
| 2023-11-15 | [zeros_polynome_quadratique.py](zeros_polynome_quadratique.py) · [Tests](test_zeros_polynome_quadratique.py) | Traiter les racines réelles, doubles et complexes. — Discriminant et stabilité numérique |
| 2023-12-13 | [transformee_laplace_numerique.py](transformee_laplace_numerique.py) · [Tests](test_transformee_laplace_numerique.py) | Intégrer f(t) exp(-s t) sur un horizon fini T. — Laplace et troncature numérique |
| 2024-01-24 | [convolutions.py](convolutions.py) · [Tests](test_convolutions.py) | Calculer une convolution complète et étudier ses propriétés. — Signaux discrets, somme et convolution |
| 2024-03-20 | [reponse_rc.py](reponse_rc.py) · [Tests](test_reponse_rc.py) | Évaluer la réponse analytique à un échelon et identifier la constante de temps. — Équation différentielle linéaire et régime transitoire |
| 2024-05-22 | [diffusion_1d.py](diffusion_1d.py) · [Tests](test_diffusion_1d.py) | Discrétiser la diffusion et respecter la condition de stabilité explicite. — Différences finies et stabilité numérique |

<!-- DENSE -->
## Ateliers à deux niveaux

Chaque fiche propose un socle, une extension, des tests et une démonstration reproductible.

| Année | Atelier | Langage | Extension |
| :--- | :--- | :--- | :--- |
| 2023 | [PSI · Filtrer un signal exponentiellement](exercice_atelier_filtre_exponentiel.md) | Python | Coefficient variable selon l’intervalle temporel |
| 2023 | [PSI · Calculer une FFT radix 2](exercice_atelier_fft_radix2.md) | Python | Transformée inverse par conjugaison |
| 2023 | [PSI · Comprendre le repliement spectral](exercice_atelier_echantillonnage_alias.md) | Python | Réduction dans la bande de Nyquist |
| 2023 | [PSI · Quantifier un signal discret](exercice_atelier_energie_signal.md) | Python | Valeur efficace et invariance au signe |
| 2024 | [PSI · Circuit RLC](exercice_atelier_circuit_rlc.md) | Python | Extension · PSI · Circuit RLC |
| 2024 | [PSI · Série de Fourier](exercice_atelier_serie_fourier.md) | Python | Extension · PSI · Série de Fourier |
| 2024 | [PSI · Masse et ressort](exercice_atelier_systeme_masse_ressort.md) | Python | Extension · PSI · Masse et ressort |
| 2024 | [PSI · Signal bruité](exercice_atelier_signal_bruite.md) | Python | Extension · PSI · Signal bruité |
