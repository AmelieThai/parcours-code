"""Calculer exactement la loi de la somme de dés équilibrés et indépendants.

Consigne : combiner les sommes possibles avec Fraction, sans simulation.
Exemple : loi_somme(2)[7] == Fraction(1, 6). Zéro dé donne la somme 0.
"""
from fractions import Fraction


def loi_somme(nombre_des, faces=6):
    if isinstance(nombre_des, bool) or not isinstance(nombre_des, int) or nombre_des < 0:
        raise ValueError("Le nombre de dés doit être un entier positif ou nul.")
    if isinstance(faces, bool) or not isinstance(faces, int) or faces < 1:
        raise ValueError("Le nombre de faces doit être un entier positif.")
    loi = {0: Fraction(1)}
    for _ in range(nombre_des):
        suivante = {}
        for somme, probabilite in loi.items():
            for face in range(1, faces + 1):
                suivante[somme + face] = suivante.get(somme + face, Fraction(0)) + probabilite / faces
        loi = suivante
    return loi


if __name__ == "__main__":
    print(loi_somme(2))
