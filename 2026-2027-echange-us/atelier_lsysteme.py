"""Réécrire une grammaire déterministe puis interpréter les segments d’une tortue.

Support de révision préparé pour la rétrospective ; Grammaire formelle, pile de branches et géométrie.
"""
import math


def reecrire(axiome,regles,iterations,max_longueur=100000):
    if not isinstance(axiome,str) or any(not isinstance(k,str) or len(k)!=1 or not isinstance(v,str) for k,v in regles.items()):
        raise ValueError("Axiome et règles textuelles à un symbole requis.")
    if isinstance(iterations,bool) or not isinstance(iterations,int) or not 0<=iterations<=20 or not isinstance(max_longueur,int) or max_longueur<0:
        raise ValueError("Paramètres de réécriture invalides.")
    mot=axiome
    if len(mot)>max_longueur:
        raise ValueError("Limite de longueur dépassée.")
    for _ in range(iterations):
        morceaux=[regles.get(c,c) for c in mot]
        if sum(map(len,morceaux))>max_longueur:
            raise ValueError("Limite de longueur dépassée.")
        mot=''.join(morceaux)
    return mot


def tortue(mot,angle=90.0,pas=1.0):
    if any(not math.isfinite(x) for x in (angle,pas)) or pas<=0:
        raise ValueError("Angle fini et pas positif requis.")
    x,y,direction=0.0,0.0,0.0
    pile,segments=[],[]
    for symbole in mot:
        if symbole=='F':
            nx,ny=x+pas*math.cos(math.radians(direction)),y+pas*math.sin(math.radians(direction))
            segments.append(((x,y),(nx,ny)))
            x,y=nx,ny
        elif symbole=='+': direction+=angle
        elif symbole=='-': direction-=angle
        elif symbole=='[': pile.append((x,y,direction))
        elif symbole==']':
            if not pile: raise ValueError("Crochet fermant sans ouverture.")
            x,y,direction=pile.pop()
    if pile: raise ValueError("Branche non refermée.")
    return segments


if __name__ == "__main__":
    print(len(tortue(reecrire("F",{"F":"F+F"},2))))
