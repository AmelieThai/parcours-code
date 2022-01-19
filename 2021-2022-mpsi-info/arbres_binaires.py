"""Consigne : insérer des clés numériques finies dans un arbre de recherche.

Exemple : inserer successivement 4,2,5 puis parcours_infixe donne [2,4,5].
Les doublons sont ignorés. L'arbre n'est pas équilibré : pire cas O(n).
"""
from dataclasses import dataclass
import math


@dataclass
class Noeud:
    valeur: float
    gauche: 'Noeud | None' = None
    droite: 'Noeud | None' = None


def inserer(racine,valeur):
    if isinstance(valeur,bool) or not isinstance(valeur,(int,float)) or not math.isfinite(valeur):
        raise ValueError("La clé doit être numérique et finie.")
    if racine is None:
        return Noeud(valeur)
    courant=racine
    while valeur != courant.valeur:
        cote='gauche' if valeur < courant.valeur else 'droite'
        enfant=getattr(courant,cote)
        if enfant is None:
            setattr(courant,cote,Noeud(valeur))
            break
        courant=enfant
    return racine


def parcours_infixe(racine):
    pile=[]
    valeurs=[]
    courant=racine
    while courant is not None or pile:
        while courant is not None:
            pile.append(courant)
            courant=courant.gauche
        courant=pile.pop()
        valeurs.append(courant.valeur)
        courant=courant.droite
    return valeurs


if __name__ == '__main__':
    arbre=None
    for cle in [4,2,5,1,3]: arbre=inserer(arbre,cle)
    print(parcours_infixe(arbre))
