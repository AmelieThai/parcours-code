"""Consigne : calculer l'aire d'un rectangle de dimensions finies non négatives.
Exemple : aire(3, 4) == 12. Les rectangles dégénérés sont permis.
"""
import math

def _dimensions(largeur,hauteur):
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 for x in (largeur,hauteur)):
        raise ValueError('Dimensions finies non négatives requises.')

def aire(largeur,hauteur):
    _dimensions(largeur,hauteur)
    return largeur*hauteur


def diagonale(largeur,hauteur):
    _dimensions(largeur,hauteur)
    return math.hypot(largeur,hauteur)


if __name__ == '__main__':
    print(aire(3,4))
