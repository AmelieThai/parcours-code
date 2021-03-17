"""Consigne : simuler n pas +1/-1 et conserver toutes les positions.

Exemple : trajectoire(4, probabilite_droite=1) donne [0,1,2,3,4].
Le générateur est local : une graine fixe rend la démonstration reproductible.
"""
import math
import random


def trajectoire(n, probabilite_droite=0.5, graine=42):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n doit être un entier positif ou nul.")
    if not math.isfinite(probabilite_droite) or not 0 <= probabilite_droite <= 1:
        raise ValueError("La probabilité doit appartenir à [0,1].")
    rng = random.Random(graine)
    positions = [0]
    for _ in range(n):
        pas = 1 if rng.random() < probabilite_droite else -1
        positions.append(positions[-1]+pas)
    return positions


if __name__ == '__main__':
    print(trajectoire(12))
