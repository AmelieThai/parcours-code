"""Consigne : convertir une longueur positive entre mm, cm, m et km.
Exemple : en_metres(250, 'cm') == 2.5.
"""
import math
FACTEURS = {'mm': 0.001, 'cm': 0.01, 'm': 1.0, 'km': 1000.0}

def en_metres(valeur, unite):
    if unite not in FACTEURS or isinstance(valeur, bool) or not isinstance(valeur, (int, float)) or not math.isfinite(valeur) or valeur < 0:
        raise ValueError('Longueur finie positive ou nulle et unité reconnue requises.')
    return valeur * FACTEURS[unite]


if __name__ == '__main__':
    print(en_metres(250, 'cm'))
