"""Consigne : calculer distance = vitesse * durée, en unités cohérentes.
Exemple : distance(12,5) == 60. Les valeurs doivent être finies et non négatives.
"""
import math

def _positifs(*valeurs):
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 for x in valeurs):
        raise ValueError('Nombres finis non négatifs requis.')

def distance(vitesse,duree):
    _positifs(vitesse,duree)
    resultat=vitesse*duree
    if not math.isfinite(resultat): raise ValueError('Distance hors plage numérique.')
    return resultat


def rencontre(vitesse_a,vitesse_b,separation):
    """Deux mobiles se rapprochent ; retourner (temps,position depuis A au départ)."""
    _positifs(vitesse_a,vitesse_b,separation)
    if separation==0: return 0.0,0.0
    vitesse_totale=vitesse_a+vitesse_b
    if vitesse_totale==0 or not math.isfinite(vitesse_totale):
        raise ValueError('Vitesse de rapprochement positive dans la plage numérique requise.')
    temps=separation/vitesse_totale
    return temps,distance(vitesse_a,temps)


if __name__ == '__main__':
    print(distance(12,5))
