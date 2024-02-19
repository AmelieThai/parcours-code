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


if __name__ == "__main__":
    print(coefficient_cos([3]*8,0))
