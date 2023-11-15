"""Consigne : calculer les deux racines de a*x²+b*x+c, avec a non nul.

Exemple : racines(1,-5,6) donne (3.0,2.0), à l'ordre près.
La formule réelle avec q limite la perte de précision par soustraction.
Les coefficients sont réels finis ; les amplitudes provoquant un débordement sont rejetées.
"""
import cmath
import math


def racines(a,b,c):
    if any(not math.isfinite(v) for v in (a,b,c)) or a==0:
        raise ValueError("Coefficients réels finis requis et a non nul.")
    discriminant=b*b-4*a*c
    if not math.isfinite(discriminant): raise ValueError("Discriminant non représentable.")
    if discriminant<0:
        d=cmath.sqrt(discriminant)
        return ((-b+d)/(2*a),(-b-d)/(2*a))
    q=-.5*(b+math.copysign(math.sqrt(discriminant),b))
    if q==0:
        return (0.0,0.0)
    return (q/a,c/q)


if __name__ == '__main__':
    print(racines(1,-5,6))
    print(racines(1,0,1))
