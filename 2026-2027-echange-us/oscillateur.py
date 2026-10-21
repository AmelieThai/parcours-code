"""Oscillateur linéaire amorti, intégré par Runge-Kutta d'ordre 4."""

import math


def simuler(omega=1.0, amortissement=0.0, x0=1.0, v0=0.0, pas=0.01, nombre_pas=1000):
    """Résout x'' + 2*amortissement*x' + omega²*x = 0.

    Retourne une liste (temps, position, vitesse), état initial inclus.
    Le modèle utilise une masse unitaire ; omega et amortissement ont
    pour unités respectives rad/s et 1/s, le pas est exprimé en secondes.
    Le pas est fixe : sa petitesse vis-à-vis des échelles du système
    reste à contrôler par comparaison avec un calcul plus fin.
    """
    if any(not math.isfinite(v) for v in (omega, amortissement, x0, v0, pas)):
        raise ValueError("Les paramètres doivent être finis.")
    if omega <= 0 or amortissement < 0 or pas <= 0:
        raise ValueError("omega et pas doivent être positifs ; l'amortissement non négatif.")
    if isinstance(nombre_pas, bool) or not isinstance(nombre_pas, int) or nombre_pas < 0:
        raise ValueError("Le nombre de pas doit être un entier non négatif.")

    def derivee(x, v):
        return v, -2 * amortissement * v - omega * omega * x

    x, v = float(x0), float(v0)
    trajectoire = [(0.0, x, v)]
    for i in range(nombre_pas):
        k1x, k1v = derivee(x, v)
        k2x, k2v = derivee(x + pas * k1x / 2, v + pas * k1v / 2)
        k3x, k3v = derivee(x + pas * k2x / 2, v + pas * k2v / 2)
        k4x, k4v = derivee(x + pas * k3x, v + pas * k3v)
        x += pas * (k1x + 2 * k2x + 2 * k3x + k4x) / 6
        v += pas * (k1v + 2 * k2v + 2 * k3v + k4v) / 6
        if not math.isfinite(x) or not math.isfinite(v):
            raise ArithmeticError("La simulation diverge ; réduire le pas et vérifier les paramètres.")
        trajectoire.append(((i + 1) * pas, x, v))
    return trajectoire


def energie(position, vitesse, omega=1.0):
    """Énergie mécanique par unité de masse, pour une pulsation donnée."""
    return 0.5 * (vitesse * vitesse + omega * omega * position * position)


if __name__ == "__main__":
    resultat = simuler(amortissement=0.1, pas=0.01, nombre_pas=1000)
    print("Dernier état (t, x, v) :", resultat[-1])
    print("Énergie initiale / finale :", energie(*resultat[0][1:]), energie(*resultat[-1][1:]))
