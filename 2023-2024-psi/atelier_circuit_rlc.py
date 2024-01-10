"""Calculer la dynamique et l’énergie d’un circuit RLC série, puis simuler par RK4.

Support de révision préparé pour la rétrospective ; Système différentiel du premier ordre et convergence du pas.
"""
import math


def derivee(q, courant, resistance=0.0, inductance=1.0, capacite=1.0, tension=0.0):
    valeurs = (q, courant, resistance, inductance, capacite, tension)
    if any(not math.isfinite(x) for x in valeurs) or resistance < 0 or inductance <= 0 or capacite <= 0:
        raise ValueError("Paramètres physiques invalides.")
    return courant, (tension - resistance * courant - q / capacite) / inductance


def energie(q, courant, inductance=1.0, capacite=1.0):
    derivee(q, courant, inductance=inductance, capacite=capacite)
    return q * q / (2 * capacite) + inductance * courant * courant / 2


if __name__ == "__main__":
    print(derivee(1,0))
