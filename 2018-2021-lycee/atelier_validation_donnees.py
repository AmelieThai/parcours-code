"""Consigne : accepter uniquement une note numérique finie entre 0 et 20.
Exemple : valider_note(12) == 12.0. Les booléens et chaînes sont refusés.
"""
import math

def valider_note(valeur):
    if isinstance(valeur,bool) or not isinstance(valeur,(int,float)) or not math.isfinite(valeur) or not 0<=valeur<=20:
        raise ValueError('Note finie comprise entre 0 et 20 requise.')
    return float(valeur)


if __name__ == '__main__':
    print(valider_note(12))
