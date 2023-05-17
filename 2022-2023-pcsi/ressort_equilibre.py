"""Consigne : calculer les longueurs de ressorts en série soumis à une force F.

Exemple : longueurs_equilibre([100,200],[1,1],10) donne [1.1,1.05].
Modèle linéaire idéal sans masse ; F<0 représente une compression.
Les résultats négatifs sont rejetés comme hors du domaine géométrique du modèle.
"""
import math


def longueurs_equilibre(raideurs,longueurs_repos,force):
    ks,ls=list(raideurs),list(longueurs_repos)
    if not ks or len(ks)!=len(ls): raise ValueError("Deux listes non vides de même taille requises.")
    if not math.isfinite(force): raise ValueError("La force doit être finie.")
    if any(not math.isfinite(k) or k<=0 for k in ks): raise ValueError("Chaque raideur doit être finie et positive.")
    if any(not math.isfinite(l) or l<0 for l in ls): raise ValueError("Les longueurs de repos doivent être finies et non négatives.")
    resultat=[l+force/k for k,l in zip(ks,ls)]
    if any(not math.isfinite(l) or l<0 for l in resultat):
        raise ValueError("Cette force sort du domaine géométrique du modèle.")
    return resultat


if __name__ == '__main__':
    print(longueurs_equilibre([100,200],[1,1],10))
