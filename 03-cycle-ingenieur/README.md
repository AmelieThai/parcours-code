# Cycle ingénieur — Modéliser, calculer, vérifier

Six exercices corrigés en **Python 3.10 ou plus**, sans dépendance externe. Ils servent de supports d'entraînement : lire la consigne, écrire une solution dans un fichier séparé, puis comparer avec le corrigé et les tests. Ces exemples pédagogiques ne constituent pas des logiciels industriels.

Depuis ce dossier :

```sh
python3 -m unittest discover -v
python3 gauss.py
python3 integration.py
python3 filtrage.py
python3 dijkstra.py
python3 simulation.py
python3 inventaire.py
```

Depuis la racine du dépôt, les tests peuvent aussi être lancés avec `python3 -m unittest discover -s 03-cycle-ingenieur -v`.

## 1. Résoudre un système linéaire — `gauss.py`

**Consigne.** Écrire `resoudre(A, b)` pour résoudre `Ax = b` sans modifier les entrées. À chaque colonne, sélectionner la ligne dont le pivot a la plus grande valeur absolue, éliminer les coefficients en dessous puis faire la substitution arrière. Signaler une matrice singulière.

**Exemple.** `resoudre([[0, 2], [1, 3]], [4, 7])` retourne `[1.0, 2.0]`. Le premier coefficient nul impose un échange de lignes.

**À comprendre.** Le pivot partiel réduit certains risques numériques ; la complexité est en O(n³). Vérifier le résidu `Ax - b` donne un contrôle indépendant du résultat. La tolérance est absolue : les systèmes très mal conditionnés ou très mal mis à l'échelle demandent d'autres outils.

**Prolongement.** Calculer la norme du résidu et comparer l'effet de différentes mises à l'échelle.

## 2. Approcher une intégrale — `integration.py`

**Consigne.** Implémenter les trapèzes composites sur `n` subdivisions. Donner la moitié du poids aux deux extrémités et gérer des bornes inversées.

**Exemple.** `trapezes(lambda x: x*x, 0, 1, 1000)` approche `1/3`. Pour une fonction affine, le résultat est exact à l'arrondi près.

**À comprendre.** La méthode demande O(n) évaluations. Pour une fonction suffisamment régulière, doubler `n` divise l'erreur par environ quatre. Une singularité ou des oscillations mal échantillonnées peuvent invalider cette approximation : aucun estimateur d'erreur adaptatif n'est inclus.

**Prolongement.** Comparer avec la méthode de Simpson et tracer l'erreur selon `n`.

## 3. Lisser un signal — `filtrage.py`

**Consigne.** Écrire une moyenne glissante de taille `k` en conservant une somme courante et une file. Retourner seulement les fenêtres complètes.

**Exemple.** `moyenne_glissante([1, 2, 3, 4, 5], 3)` retourne `[2.0, 3.0, 4.0]`.

**À comprendre.** Le coût est O(N), la fenêtre utilise O(k) mémoire et la sortie O(N). Chaque valeur correspond au dernier instant de sa fenêtre : le lissage introduit un retard et atténue aussi certaines variations du signal. Les erreurs d'arrondi peuvent s'accumuler sur des séries extrêmement longues.

**Prolongement.** Comparer le filtre à une moyenne exponentielle sur une impulsion et sur un signal bruité.

## 4. Trouver un meilleur chemin — `dijkstra.py`

**Consigne.** Calculer les distances depuis un sommet en utilisant un tas de priorité. Refuser les poids négatifs ; laisser les sommets inaccessibles à l'infini.

**Exemple.** Dans `{'A': {'B': 9, 'C': 1}, 'C': {'B': 2}}`, la distance de A à B vaut 3 en passant par C.

**À comprendre.** Une ancienne entrée du tas peut devenir obsolète et doit être ignorée. Avec cette implémentation par entrées multiples, le coût est O((V + E) log(V + E)) et la mémoire peut atteindre O(V + E). Le graphe est orienté ; ajouter les arcs inverses pour un réseau non orienté. La fonction retourne des distances, pas les itinéraires.

**Prolongement.** Mémoriser les prédécesseurs pour reconstruire les chemins et étudier pourquoi les poids négatifs nécessitent une autre méthode.

## 5. Simuler une expérience aléatoire — `simulation.py`

**Consigne.** Simuler `n` essais indépendants de Bernoulli avec probabilité `p`, puis retourner le nombre de succès et la fréquence. Utiliser un générateur local initialisé par une graine.

**Exemple.** `simuler_succes(0.3, 10000, graine=42)` produit une expérience reproductible dont la fréquence est proche de 0,3.

**À comprendre.** Une graine fixe facilite les comparaisons et les tests ; elle ne garantit pas une estimation précise. L'erreur aléatoire typique décroît en `1/sqrt(n)`. Le modèle suppose des essais indépendants de même probabilité. Le générateur convient à la simulation, pas à la cryptographie.

**Prolongement.** Répéter l'expérience avec plusieurs graines et étudier la dispersion des fréquences.

## 6. Modéliser un inventaire — `inventaire.py`

**Consigne.** Créer un article immuable avec `dataclass`, puis un inventaire permettant ajout, retrait et calcul de la valeur. Empêcher les stocks négatifs et les références ambiguës.

**Exemple.** Trois bobines à 1 990 centimes, puis le retrait d'une bobine : quantité restante 2 et valeur 3 980 centimes.

**À comprendre.** Les prix sont des entiers en centimes pour éviter les erreurs d'arrondi monétaires. Les invariants sont vérifiés avant mutation ; chaque inventaire possède ses propres dictionnaires. Le modèle est en mémoire, sans persistance ni garantie de concurrence. Il représente des quantités entières et une seule devise implicite.

**Prolongement.** Ajouter la sérialisation JSON, un journal des mouvements puis des transactions SQLite.

## Vérification

Les tests couvrent les résultats connus et les cas limites : pivot nul, matrice singulière, convergence des trapèzes, signal constant, sommets inaccessibles, graine stable, stock insuffisant et absence de mutation après refus.
