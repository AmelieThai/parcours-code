"""Évaluer un oscillateur mécanique puis intégrer sa trajectoire par Verlet.

Support de révision préparé pour la rétrospective ; Force de rappel, énergie et stabilité d’un intégrateur explicite.
"""
import math


def acceleration(position, raideur=1.0, masse=1.0):
    if any(not math.isfinite(x) for x in (position,raideur,masse)) or raideur < 0 or masse <= 0:
        raise ValueError("Position finie, raideur non négative et masse positive requises.")
    return -raideur*position/masse


def energie(position,vitesse,raideur=1.0,masse=1.0):
    acceleration(position,raideur,masse)
    if not math.isfinite(vitesse):
        raise ValueError("Vitesse finie requise.")
    return (masse*vitesse*vitesse+raideur*position*position)/2


if __name__ == "__main__":
    print(acceleration(2,3,2))
