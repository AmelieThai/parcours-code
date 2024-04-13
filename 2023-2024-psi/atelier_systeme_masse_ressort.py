"""Évaluer un oscillateur mécanique puis intégrer sa trajectoire par Verlet.

Support de révision préparé pour la rétrospective ; Force de rappel, énergie et stabilité d’un intégrateur explicite.
"""
import math


def acceleration(position, raideur=1.0, masse=1.0):
    if any(not math.isfinite(x) for x in (position,raideur,masse)) or raideur < 0 or masse <= 0:
        raise ValueError("Position finie, raideur non négative et masse positive requises.")
    return -raideur*position/masse


def energie(position,vitesse,raideur=1.0,masse=1.0):
    acceleration(position,raideur,masse)
    if not math.isfinite(vitesse):
        raise ValueError("Vitesse finie requise.")
    return (masse*vitesse*vitesse+raideur*position*position)/2


def simuler(x0,v0,pas=0.01,nombre_pas=100,raideur=1.0,masse=1.0):
    energie(x0,v0,raideur,masse)
    if not math.isfinite(pas) or pas <= 0 or isinstance(nombre_pas,bool) or not isinstance(nombre_pas,int) or not 0 <= nombre_pas <= 100000:
        raise ValueError("Pas positif et nombre d’itérations borné requis.")
    if raideur and pas*math.sqrt(raideur/masse) >= 2:
        raise ValueError("Verlet exige ici pas*omega < 2 pour la stabilité.")
    x,v=x0,v0
    etats=[(0.0,x,v)]
    for n in range(nombre_pas):
        a=acceleration(x,raideur,masse)
        nouveau=x+pas*v+pas*pas*a/2
        v+=pas*(a+acceleration(nouveau,raideur,masse))/2
        x=nouveau
        etats.append(((n+1)*pas,x,v))
    return etats


if __name__ == "__main__":
    print(round(simuler(1,0)[-1][1],6))
