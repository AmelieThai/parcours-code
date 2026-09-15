"""Construire un périodogramme puis moyenner des segments recouvrants.

Support de révision préparé pour la rétrospective ; Densité spectrale bilatérale et compromis de segmentation.
"""
import cmath
import math


def periodogramme(signal,fs=1.0):
    signal=list(signal)
    if not signal or any(not math.isfinite(x) for x in signal) or not math.isfinite(fs) or fs<=0:
        raise ValueError("Signal fini non vide et fréquence positive requis.")
    n=len(signal)
    return [abs(sum(x*cmath.exp(-2j*math.pi*k*i/n) for i,x in enumerate(signal)))**2/(fs*n) for k in range(n)]


if __name__ == "__main__":
    print([round(x,6) for x in periodogramme([1,-1],2)])
