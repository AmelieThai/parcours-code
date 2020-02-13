"""Consigne : calculer la médiane sans modifier les données.
Exemple : mediane([9,1,3,5]) == 4. Une série vide est refusée.
"""
import math

def _trier(valeurs):
    valeurs=list(valeurs)
    if not valeurs or any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in valeurs):
        raise ValueError('Série non vide de nombres finis requise.')
    return sorted(valeurs)

def mediane(valeurs):
    v=_trier(valeurs); milieu=len(v)//2
    return v[milieu] if len(v)%2 else (v[milieu-1]+v[milieu])/2


if __name__ == '__main__':
    print(mediane([9,1,3,5]))
