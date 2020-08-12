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


def trajectoire(hauteur,pas,g=9.81):
    """Retourner (temps,hauteur,vitesse descendante), impact inclus ; au plus 100001 points."""
    fin=temps_chute(hauteur,g)
    if isinstance(pas,bool) or not isinstance(pas,(int,float)) or not math.isfinite(pas) or pas<=0:
        raise ValueError('Pas fini positif requis.')
    rapport=fin/pas
    if not math.isfinite(rapport) or rapport>99999: raise ValueError('Trop de points demandés.')
    temps=[min(k*pas,fin) for k in range(int(rapport)+1)]
    if temps[-1]<fin: temps.append(fin)
    return [(t,0.0 if t==fin else max(0.0,hauteur-g*t*t/2),g*t) for t in temps]


if __name__ == '__main__':
    print(temps_chute(20,10))
