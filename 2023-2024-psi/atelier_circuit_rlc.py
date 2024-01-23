"""Calculer la dynamique et l’énergie d’un circuit RLC série, puis simuler par RK4.

Support de révision préparé pour la rétrospective ; Système différentiel du premier ordre et convergence du pas.
"""
import math


def derivee(q, courant, resistance=0.0, inductance=1.0, capacite=1.0, tension=0.0):
    valeurs = (q, courant, resistance, inductance, capacite, tension)
    if any(not math.isfinite(x) for x in valeurs) or resistance < 0 or inductance <= 0 or capacite <= 0:
        raise ValueError("Paramètres physiques invalides.")
    return courant, (tension - resistance * courant - q / capacite) / inductance


def energie(q, courant, inductance=1.0, capacite=1.0):
    derivee(q, courant, inductance=inductance, capacite=capacite)
    return q * q / (2 * capacite) + inductance * courant * courant / 2


def simuler(q0, i0, pas=0.01, nombre_pas=100, resistance=0.0, inductance=1.0, capacite=1.0):
    derivee(q0, i0, resistance, inductance, capacite)
    if not math.isfinite(pas) or pas <= 0 or isinstance(nombre_pas, bool) or not isinstance(nombre_pas, int) or not 0 <= nombre_pas <= 100000:
        raise ValueError("Pas positif et nombre d’itérations borné requis.")
    q, courant = q0, i0
    resultat = [(0.0, q, courant)]
    for k in range(nombre_pas):
        f = lambda a,b: derivee(a,b,resistance,inductance,capacite)
        a,b = f(q,courant)
        c,d = f(q+pas*a/2,courant+pas*b/2)
        e,g = f(q+pas*c/2,courant+pas*d/2)
        h,j = f(q+pas*e,courant+pas*g)
        q += pas*(a+2*c+2*e+h)/6
        courant += pas*(b+2*d+2*g+j)/6
        resultat.append(((k+1)*pas,q,courant))
    return resultat


if __name__ == "__main__":
    print(round(simuler(1,0)[-1][1],6))
