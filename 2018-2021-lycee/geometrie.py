"""Calculer l'aire d'un disque et la longueur d'une diagonale.

Consigne : appliquer pi*r² et le théorème de Pythagore à des longueurs finies.
Exemple : diagonale_rectangle(3, 4) == 5.0.
"""
import math


def _longueur(valeur):
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)) or not math.isfinite(valeur) or valeur < 0:
        raise ValueError("Une longueur doit être un nombre fini positif ou nul.")
    return valeur


def aire_disque(rayon):
    return math.pi * _longueur(rayon) ** 2


def diagonale_rectangle(largeur, hauteur):
    return math.hypot(_longueur(largeur), _longueur(hauteur))


if __name__ == "__main__":
    print(aire_disque(2), diagonale_rectangle(3, 4))
