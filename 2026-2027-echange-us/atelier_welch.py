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


def welch(signal,fs,taille,chevauchement=0):
    """Fenêtre rectangulaire, spectre bilatéral ; queue incomplète ignorée."""
    signal=list(signal)
    if isinstance(taille,bool) or not isinstance(taille,int) or not 1<=taille<=len(signal):
        raise ValueError("La taille doit être comprise entre 1 et la longueur du signal.")
    if isinstance(chevauchement,bool) or not isinstance(chevauchement,int) or not 0<=chevauchement<taille:
        raise ValueError("Le chevauchement doit être inférieur à la taille.")
    spectres=[periodogramme(signal[i:i+taille],fs) for i in range(0,len(signal)-taille+1,taille-chevauchement)]
    return [sum(ligne[k] for ligne in spectres)/len(spectres) for k in range(taille)]


if __name__ == "__main__":
    print([round(x,6) for x in welch([1,-1]*4,4,4,2)])
