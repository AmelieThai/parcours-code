"""Consigne : calculer une moyenne pondérée de notes entre 0 et 20.
Exemple : moyenne([10,16],[1,2]) == 14. Les coefficients sont positifs.
"""
import math

def _donnees(notes,coefficients):
    notes,coefficients=list(notes),list(coefficients)
    if not notes or len(notes)!=len(coefficients): raise ValueError('Listes non vides de même taille requises.')
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or not 0<=x<=20 for x in notes):
        raise ValueError('Notes finies de 0 à 20 requises.')
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or x<=0 for x in coefficients):
        raise ValueError('Coefficients finis positifs requis.')
    return notes,coefficients

def moyenne(notes,coefficients):
    notes,coefficients=_donnees(notes,coefficients)
    return math.fsum(n*c for n,c in zip(notes,coefficients))/math.fsum(coefficients)


def necessaire(notes,coefficients,objectif,coefficient_prochain):
    """Note requise, éventuellement hors [0,20] si l'objectif est déjà acquis/impossible."""
    notes,coefficients=_donnees(notes,coefficients)
    _donnees([objectif],[coefficient_prochain])
    return (objectif*(math.fsum(coefficients)+coefficient_prochain)-math.fsum(n*c for n,c in zip(notes,coefficients)))/coefficient_prochain


if __name__ == '__main__':
    print(moyenne([10,16],[1,2]))
