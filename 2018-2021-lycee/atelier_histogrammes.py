"""Consigne : compter les valeurs dans des classes [a,b[, dernière borne incluse.
Exemple : compter([0,1,2,3],[0,2,4]) == [2,2]. Les valeurs hors bornes sont refusées.
"""
import math

def _reels(valeurs):
    valeurs=list(valeurs)
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in valeurs):
        raise ValueError('Nombres réels finis requis.')
    return valeurs

def compter(valeurs,bornes):
    valeurs,bornes=_reels(valeurs),_reels(bornes)
    if len(bornes)<2 or any(a>=b for a,b in zip(bornes,bornes[1:])):
        raise ValueError('Au moins deux bornes strictement croissantes requises.')
    effectifs=[0]*(len(bornes)-1)
    for x in valeurs:
        if not bornes[0]<=x<=bornes[-1]: raise ValueError('Valeur hors classes.')
        for i in range(len(effectifs)):
            if x<bornes[i+1] or i==len(effectifs)-1:
                effectifs[i]+=1; break
    return effectifs


def densites(valeurs,bornes):
    valeurs,bornes=list(valeurs),list(bornes)
    effectifs=compter(valeurs,bornes)
    if not valeurs: raise ValueError('Un histogramme de densité exige des données.')
    return [n/(len(valeurs)*(b-a)) for n,a,b in zip(effectifs,bornes,bornes[1:])]


if __name__ == '__main__':
    print(compter([0,1,2,3],[0,2,4]))
