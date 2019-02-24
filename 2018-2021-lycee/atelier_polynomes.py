"""Consigne : évaluer par Horner des coefficients classés du constant au plus haut.
Exemple : evaluer([1,2,3],2) == 17. La liste vide représente le polynôme nul.
"""
import math

def _coefficients(coefficients):
    coefficients=list(coefficients)
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in coefficients):
        raise ValueError('Coefficients numériques finis requis.')
    return coefficients

def evaluer(coefficients,x):
    coefficients=_coefficients(coefficients)
    _coefficients([x]); resultat=0
    for c in reversed(coefficients): resultat=resultat*x+c
    return resultat


def derivee(coefficients):
    coefficients=_coefficients(coefficients)
    return [i*coefficients[i] for i in range(1,len(coefficients))] or [0]


if __name__ == '__main__':
    print(evaluer([1,2,3],2))
