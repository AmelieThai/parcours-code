# PCSI · 2022–2023

Rétrospective pédagogique **reconstruite le 8 décembre 2026** avec l’aide de Codex. Les dates désignent l’étape d’études confirmée ; les corrigés ont été préparés aujourd’hui et ne sont pas présentés comme des travaux originaux de l’établissement.

**Python 3.10 ou plus**, bibliothèque standard uniquement. Depuis ce dossier :

```sh
python3 -m unittest discover -s . -p 'test_*.py' -v
```

Pour chaque exercice, lire la consigne, essayer sa propre solution puis comparer avec le corrigé et les tests. Les tests de chaque exercice peuvent être exécutés séparément dès que son code et son fichier de test sont présents.

## 1. Résoudre un système linéaire — `gauss.py`

**Consigne.** Écrire `resoudre(A, b)` pour résoudre `Ax = b` sans modifier les entrées. À chaque colonne, sélectionner la ligne dont le pivot a la plus grande valeur absolue, éliminer les coefficients en dessous puis faire la substitution arrière. Signaler une matrice singulière.

**Exemple.** `resoudre([[0, 2], [1, 3]], [4, 7])` retourne `[1.0, 2.0]`. Le premier coefficient nul impose un échange de lignes.

**À comprendre.** Le pivot partiel réduit certains risques numériques ; la complexité est en O(n³). Vérifier le résidu `Ax - b` donne un contrôle indépendant du résultat. La tolérance est absolue : les systèmes très mal conditionnés ou très mal mis à l'échelle demandent d'autres outils.

**Prolongement.** Calculer la norme du résidu et comparer l'effet de différentes mises à l'échelle.


**Test isolé :** `python3 -m unittest test_gauss -v`.

## 2. Approcher une intégrale — `integration.py`

**Consigne.** Implémenter les trapèzes composites sur `n` subdivisions. Donner la moitié du poids aux deux extrémités et gérer des bornes inversées.

**Exemple.** `trapezes(lambda x: x*x, 0, 1, 1000)` approche `1/3`. Pour une fonction affine, le résultat est exact à l'arrondi près.

**À comprendre.** La méthode demande O(n) évaluations. Pour une fonction suffisamment régulière, doubler `n` divise l'erreur par environ quatre. Une singularité ou des oscillations mal échantillonnées peuvent invalider cette approximation : aucun estimateur d'erreur adaptatif n'est inclus.

**Prolongement.** Comparer avec la méthode de Simpson et tracer l'erreur selon `n`.


**Test isolé :** `python3 -m unittest test_integration -v`.

<!-- EXTENSION -->
## Exercices supplémentaires

Chaque exercice est autonome, documenté dans ses commentaires et accompagné de tests.

| Repère | Exercice | Consigne et compétence |
| :--- | :--- | :--- |
| 2022-10-19 | [methode_newton.py](methode_newton.py) · [Tests](test_methode_newton.py) | Itérer avec la dérivée et contrôler la convergence. — Méthode de Newton |
| 2022-11-16 | [interpolation_lagrange.py](interpolation_lagrange.py) · [Tests](test_interpolation_lagrange.py) | Construire le polynôme passant par des points distincts. — Interpolation polynomiale |
| 2022-12-14 | [derivee_numerique.py](derivee_numerique.py) · [Tests](test_derivee_numerique.py) | Comparer précision et taille du pas de calcul. — Dérivation numérique |
| 2023-01-18 | [euler_explicite.py](euler_explicite.py) · [Tests](test_euler_explicite.py) | Approcher une trajectoire scalaire à pas constant. — Équation différentielle et erreur |
| 2023-03-15 | [integration_simpson.py](integration_simpson.py) · [Tests](test_integration_simpson.py) | Combiner les valeurs aux nœuds avec des poids alternés. — Quadrature composite de Simpson |
| 2023-05-17 | [ressort_equilibre.py](ressort_equilibre.py) · [Tests](test_ressort_equilibre.py) | Appliquer la loi de Hooke à plusieurs ressorts soumis à la même force. — Modèle mécanique linéaire |
