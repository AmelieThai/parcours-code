"""Filtre causal par moyenne glissante avec fenêtre complète uniquement."""
from collections import deque
import math


def moyenne_glissante(signal, taille):
    """Retourne N-taille+1 moyennes, sans remplissage aux bords.

    Chaque résultat correspond au dernier instant de sa fenêtre. Le filtre
    lisse le bruit, mais atténue également des variations rapides utiles.
    """
    if not isinstance(taille, int) or isinstance(taille, bool) or taille < 1:
        raise ValueError("La taille doit être un entier positif.")
    fenetre = deque()
    somme = 0.0
    resultat = []
    for valeur in signal:
        if not math.isfinite(valeur):
            raise ValueError("Le signal doit contenir des valeurs finies.")
        fenetre.append(valeur)
        somme += valeur
        if len(fenetre) > taille:
            somme -= fenetre.popleft()
        if len(fenetre) == taille:
            resultat.append(somme / taille)
    return resultat


if __name__ == "__main__":
    print(moyenne_glissante([2, 4, 9, 3, 2], 3))  # [5.0, 16/3, 14/3]
