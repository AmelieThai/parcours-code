"""Consigne : estimer pi par tirages dans le carré unité.

Exemple : estimer_pi(100000, graine=42) donne environ 3.14.
Le quart de disque a une aire pi/4. L'erreur statistique est en 1/sqrt(N),
sans garantie d'erreur absolue pour un tirage particulier.
"""
import random


def estimer_pi(nombre_tirages, graine=42):
    if isinstance(nombre_tirages, bool) or not isinstance(nombre_tirages, int) or nombre_tirages <= 0:
        raise ValueError("Le nombre de tirages doit être un entier positif.")
    rng = random.Random(graine)
    dedans = 0
    for _ in range(nombre_tirages):
        x, y = rng.random(), rng.random()
        dedans += x * x + y * y <= 1
    return 4 * dedans / nombre_tirages


if __name__ == "__main__":
    print(estimer_pi(100000))
