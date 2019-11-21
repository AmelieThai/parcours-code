"""Consigne : transposer une matrice rectangulaire numérique.
Exemple : transposee([[1,2],[3,4]]) == [[1,3],[2,4]]. [] donne [].
"""
import math

def _matrice(matrice):
    lignes=[list(ligne) for ligne in matrice]
    if lignes and any(len(ligne)!=len(lignes[0]) for ligne in lignes): raise ValueError('Matrice rectangulaire requise.')
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for ligne in lignes for x in ligne):
        raise ValueError('Coefficients numériques finis requis.')
    return lignes

def transposee(matrice):
    lignes=_matrice(matrice)
    return [list(colonne) for colonne in zip(*lignes)] if lignes else []


def multiplier(a,b):
    a,b=_matrice(a),_matrice(b)
    if not a or not b or len(a[0])!=len(b): raise ValueError('Matrices non vides de dimensions compatibles requises.')
    colonnes=transposee(b)
    return [[sum(x*y for x,y in zip(ligne,colonne)) for colonne in colonnes] for ligne in a]


if __name__ == '__main__':
    print(transposee([[1,2],[3,4]]))
