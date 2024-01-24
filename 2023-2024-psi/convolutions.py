"""Consigne : calculer une convolution discrète complète sans bibliothèque.

Exemple : convoluer([1, 2], [3, 4]) donne [3, 10, 8]. Les séquences
finies sont prolongées par zéro ; le coût est O(N*M).
"""
import math


def convoluer(signal, noyau):
    a, b = [float(x) for x in signal], [float(x) for x in noyau]
    if any(not math.isfinite(x) for x in a + b):
        raise ValueError("Les valeurs doivent être finies.")
    if not a or not b:
        return []
    resultat = [0.0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, h in enumerate(b):
            resultat[i + j] += x * h
    return resultat


if __name__ == "__main__":
    print(convoluer([1, 2, 3], [0.5, 0.5]))
