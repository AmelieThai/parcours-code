"""Consigne : calculer le périmètre d'un triangle non dégénéré.
Exemple : perimetre(3,4,5) == 12 ; les côtés doivent être finis et positifs.
"""
import math

def _cotes(a,b,c):
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or x<=0 for x in (a,b,c)):
        raise ValueError('Côtés finis strictement positifs requis.')
    x,y,z=sorted((a,b,c))
    if x+y<=z: raise ValueError('Inégalité triangulaire non satisfaite.')
    return x,y,z

def perimetre(a,b,c):
    _cotes(a,b,c)
    return a+b+c


def aire(a,b,c):
    """Aire de Héron ; données modérées pour éviter débordement et arrondi extrême."""
    x,y,z=_cotes(a,b,c)
    s=(x+y+z)/2
    resultat=math.sqrt(max(0.0,s*(s-x)*(s-y)*(s-z)))
    if not math.isfinite(resultat): raise ValueError('Aire hors plage numérique.')
    return resultat


if __name__ == '__main__':
    print(perimetre(3,4,5))
