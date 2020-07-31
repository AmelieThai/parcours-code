"""Consigne : calculer le temps de chute depuis le repos sans frottement.
Exemple : temps_chute(20,10) == 2. Hauteur >= 0 et gravité > 0, en SI.
"""
import math

def temps_chute(hauteur,g=9.81):
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in (hauteur,g)) or hauteur<0 or g<=0:
        raise ValueError('Hauteur finie non négative et gravité finie positive requises.')
    temps=math.sqrt(2*(hauteur/g))
    if not math.isfinite(temps): raise ValueError('Temps hors plage numérique.')
    return temps


if __name__ == '__main__':
    print(temps_chute(20,10))
