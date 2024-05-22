"""Consigne : discrétiser la diffusion 1D par Euler explicite.

Exemple : une impulsion [0,0,1,0,0], avec r=alpha*dt/dx²=0.25,
devient [0,0.25,0.5,0.25,0] après un pas. Les bords sont fixés.
La stabilité impose r <= 1/2 ; le modèle utilise un maillage uniforme.
"""
import math


def diffuser(temperatures, alpha, dt, dx, nombre_pas=1):
    valeurs = [float(x) for x in temperatures]
    if len(valeurs) < 3 or any(not math.isfinite(x) for x in valeurs):
        raise ValueError("Au moins trois températures finies sont nécessaires.")
    if any(not math.isfinite(x) for x in (alpha, dt, dx)) or alpha < 0 or dt <= 0 or dx <= 0:
        raise ValueError("alpha non négatif, dt et dx positifs et finis requis.")
    if isinstance(nombre_pas, bool) or not isinstance(nombre_pas, int) or nombre_pas < 0:
        raise ValueError("Le nombre de pas doit être un entier non négatif.")
    r = alpha * dt / dx / dx
    if not math.isfinite(r) or r > 0.5:
        raise ValueError("Le schéma explicite exige alpha*dt/dx² <= 0.5.")
    for _ in range(nombre_pas):
        valeurs = [valeurs[0]] + [
            r * valeurs[i - 1] + (1 - 2 * r) * valeurs[i] + r * valeurs[i + 1]
            for i in range(1, len(valeurs) - 1)
        ] + [valeurs[-1]]
    return valeurs


if __name__ == "__main__":
    print(diffuser([0, 0, 1, 0, 0], 1, 0.25, 1, 4))
