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
