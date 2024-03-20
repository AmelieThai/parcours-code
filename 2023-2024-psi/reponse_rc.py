"""Consigne : étudier la réponse analytique d'un circuit RC à un échelon.

Exemple : tension(1, 1, 1) vaut 1-exp(-1). Modèle idéal linéaire,
résistance en ohms, capacité en farads, temps en secondes.
"""
import math


def tension(temps, resistance, capacite, entree=1.0, initiale=0.0):
    if any(not math.isfinite(x) for x in (temps, resistance, capacite, entree, initiale)):
        raise ValueError("Les paramètres doivent être finis.")
    if temps < 0 or resistance <= 0 or capacite <= 0:
        raise ValueError("Temps non négatif, résistance et capacité positives requis.")
    constante = resistance * capacite
    if not math.isfinite(constante) or constante == 0:
        raise ValueError("La constante RC est hors de la plage numérique.")
    exponentielle = math.exp(-temps / constante)
    # expm1 préserve les très petits temps et évite initiale-entree,
    # qui pourrait déborder pour deux grandes amplitudes opposées.
    complement = -math.expm1(-temps / constante)
    return exponentielle * initiale + complement * entree


if __name__ == "__main__":
    for t in (0, 1, 3, 5):
        print(t, tension(t, 1000, 0.001))
