"""Transformée de Fourier discrète directe, pour de petits signaux réels."""

import cmath
import math


def dft(echantillons):
    """Retourne N coefficients complexes non normalisés, en O(N²).

    Convention : X[k] = somme(x[n] * exp(-2j*pi*k*n/N)).
    Les échantillons sont réels et finis. Une entrée vide est refusée.
    """
    valeurs = [float(x) for x in echantillons]
    if not valeurs or any(not math.isfinite(x) for x in valeurs):
        raise ValueError("Le signal doit contenir des nombres réels finis.")
    taille = len(valeurs)
    return [
        sum(x * cmath.exp(-2j * math.pi * k * n / taille) for n, x in enumerate(valeurs))
        for k in range(taille)
    ]


def spectre_unilateral(echantillons, frequence_echantillonnage):
    """Retourne les couples (fréquence, amplitude) du spectre unilatéral.

    Les amplitudes des fréquences strictement entre 0 et Nyquist sont
    doublées ; la composante continue et Nyquist ne le sont pas.
    Aucune fenêtre n'est appliquée : les signaux non périodiques dans
    l'intervalle d'observation peuvent produire de la fuite spectrale.
    """
    if not math.isfinite(frequence_echantillonnage) or frequence_echantillonnage <= 0:
        raise ValueError("La fréquence d'échantillonnage doit être positive et finie.")
    coefficients = dft(echantillons)
    taille = len(coefficients)
    resultat = []
    for k in range(taille // 2 + 1):
        est_nyquist = taille % 2 == 0 and k == taille // 2
        facteur = 1 if k == 0 or est_nyquist else 2
        resultat.append((k * frequence_echantillonnage / taille, facteur * abs(coefficients[k]) / taille))
    return resultat


if __name__ == "__main__":
    fs = 32
    signal = [2 * math.cos(2 * math.pi * 4 * n / fs) for n in range(fs)]
    print("Fréquence et amplitude dominantes :", max(spectre_unilateral(signal, fs), key=lambda p: p[1]))
