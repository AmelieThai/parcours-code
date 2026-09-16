"""Consigne : implémenter un filtre FIR causal avec état initial nul.

Exemple : filtrer([1,2,3], [0.5,0.5]) donne [0.5,1.5,2.5].
La sortie a la longueur de l'entrée. Les coefficients décrivent la réponse
impulsionnelle ; l'effet de bord initial vient du prolongement par zéro.
Inspiration générique signal, sans attribution à un cours particulier.
"""
import math


def filtrer(echantillons, coefficients):
    x, h = [float(v) for v in echantillons], [float(v) for v in coefficients]
    if not h or any(not math.isfinite(v) for v in x + h):
        raise ValueError("Coefficients non vides et valeurs finies requis.")
    return [sum(h[k] * x[n - k] for k in range(min(n + 1, len(h)))) for n in range(len(x))]


if __name__ == "__main__":
    print(filtrer([1, 2, 3, 4], [0.5, 0.5]))
