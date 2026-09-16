# Échange aux États-Unis — Calcul, signaux et création

Trois mini-exercices transversaux en **Python 3.10 ou plus récent**, sans dépendance externe. Ce sont des supports pédagogiques préparés pour cette rétrospective, à prolonger avec les notions effectivement étudiées.

Les références de cours communiquées sont **ECE 116, ECE 148N et VIS 147**, avec une mention **MAE** à préciser. L'université et les intitulés exacts ne sont pas vérifiés : ces exercices constituent des inspirations générales en calcul scientifique, signaux et création visuelle, sans correspondance officielle avec ces cours.

Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
python3 signal_discret.py
python3 oscillateur.py
python3 art_generatif.py > mosaique.svg
```

La dernière commande crée un fichier SVG que l'on peut ouvrir dans un navigateur. Ce résultat peut être régénéré à tout moment à partir de la graine.

## 1. Distinguer les fréquences d'un signal — `signal_discret.py`

**Consigne.** Implémenter directement la transformée de Fourier discrète, puis construire un spectre unilatéral en fréquence et en amplitude. Retrouver une sinusoïde d'amplitude et de fréquence connues.

**Exemple.** Un cosinus de 6 Hz et d'amplitude 2, échantillonné à 48 Hz sur 24 points, doit produire son pic à 6 Hz avec une amplitude proche de 2.

**À comprendre.** La DFT naïve coûte O(N²), contre O(N log N) pour une FFT. Les fréquences sont espacées de `fs/N`. Le doublement des amplitudes concerne les paires de fréquences positives et négatives ; la composante continue et Nyquist sont particulières. Un signal dont le nombre de périodes n'est pas entier dans la fenêtre produit une fuite spectrale.

**À prolonger.** Ajouter une fenêtre de Hann et observer la largeur du pic et l'évolution de son amplitude.

## 2. Simuler un oscillateur amorti — `oscillateur.py`

**Consigne.** Transformer l'équation `x'' + 2γx' + ω²x = 0` en un système du premier ordre. Avancer position et vitesse par Runge-Kutta d'ordre 4, puis comparer à une solution connue et à un pas deux fois plus petit.

**Exemple.** Sans amortissement, avec `ω = 1`, `x(0) = 1` et `v(0) = 0`, la position attendue est `cos(t)`.

**À comprendre.** Le calcul est en O(nombre de pas), et la trajectoire stockée utilise autant de mémoire. RK4 est explicite et le pas est fixe : il faut contrôler sa stabilité et sa précision. Dans un régime suffisamment régulier, diviser le pas par deux réduit l'erreur globale d'un facteur proche de 16. L'énergie décroît dans le modèle amorti et reste presque constante dans le modèle non amorti si le pas est assez fin.

**À prolonger.** Ajouter une force sinusoïdale et explorer la résonance sans confondre instabilité numérique et réponse physique.

## 3. Composer une mosaïque déterministe — `art_generatif.py`

**Consigne.** Construire un SVG de diagonales en grille, avec une palette violet/cyan. Un générateur pseudo-aléatoire local choisit les orientations et les couleurs. Une même graine doit reproduire exactement le même document.

**Exemple.** `creer_mosaique(colonnes=3, lignes=2, taille=20, graine=42)` retourne un SVG de 60 × 40 contenant six diagonales.

**À comprendre.** Le dessin sépare règle, paramètres et réalisation. La représentation vectorielle reste nette en changeant la taille d'affichage. La génération et la taille du document sont en O(lignes × colonnes). Ce générateur n'est pas adapté à des usages cryptographiques.

**À prolonger.** Remplacer les diagonales par des arcs, imposer une symétrie et documenter l'effet perceptif des contraintes.

## Vérifications

Les tests sont séparés par exercice : conservation de l'énergie de Parseval et amplitude spectrale, comparaison de l'oscillateur à une solution analytique et convergence de RK4, validité XML et reproductibilité des mosaïques.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2026-09-16 | [filtre_fir.py](filtre_fir.py) · [Tests](test_filtre_fir.py) | Appliquer une réponse impulsionnelle à un signal avec état initial nul. — Filtrage discret et effets de bord |
| 2026-10-14 | [commande_pid.py](commande_pid.py) · [Tests](test_commande_pid.py) | Coder un PID discret avec saturation et intégration conditionnelle. — Commande discrète et anti-windup |
| 2026-11-11 | [courbes_bezier.py](courbes_bezier.py) · [Tests](test_courbes_bezier.py) | Évaluer une courbe plane par interpolations successives. — De Casteljau et géométrie de la création visuelle |

<!-- DENSE -->
## Ateliers à deux niveaux

Chaque fiche propose un socle, une extension, des tests et une démonstration reproductible.

| Année | Atelier | Langage | Extension |
| :--- | :--- | :--- | :--- |
| 2026 | [Échange US · Spectre de Welch](exercice_atelier_welch.md) | Python | Extension · Échange US · Spectre de Welch |
| 2026 | [Échange US · Kalman scalaire](exercice_atelier_filtre_kalman.md) | Python | Extension · Échange US · Kalman scalaire |
| 2026 | [Échange US · Automate cellulaire](exercice_atelier_automate_cellulaire.md) | Python | Extension · Échange US · Automate cellulaire |
| 2026 | [Échange US · L-système](exercice_atelier_lsysteme.md) | Python | Extension · Échange US · L-système |
