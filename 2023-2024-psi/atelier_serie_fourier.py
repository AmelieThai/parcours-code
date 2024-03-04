"""Calculer un coefficient cosinus discret, puis approcher un signal carré par harmoniques impaires.

Support de révision préparé pour la rétrospective ; Projection trigonométrique et troncature de série.
"""
import math


def coefficient_cos(signal, harmonique):
    signal = [float(x) for x in signal]
    if not signal or any(not math.isfinite(x) for x in signal) or isinstance(harmonique,bool) or not isinstance(harmonique,int) or harmonique < 0:
        raise ValueError("Signal fini non vide et harmonique entier non négatif requis.")
    facteur = 1 if harmonique == 0 else 2
    return facteur*sum(x*math.cos(2*math.pi*harmonique*n/len(signal)) for n,x in enumerate(signal))/len(signal)


def carre(temps, nombre_harmoniques):
    """Série tronquée d’un carré de période 2*pi ; oscillations de Gibbs aux sauts."""
    if not math.isfinite(temps) or isinstance(nombre_harmoniques,bool) or not isinstance(nombre_harmoniques,int) or not 1 <= nombre_harmoniques <= 10000:
        raise ValueError("Temps fini et nombre d’harmoniques entre 1 et 10000 requis.")
    return 4/math.pi*sum(math.sin((2*k+1)*temps)/(2*k+1) for k in range(nombre_harmoniques))


if __name__ == "__main__":
    print(round(carre(math.pi/2,3),6))
