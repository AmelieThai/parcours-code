"""Corriger une estimation scalaire puis filtrer une suite avec bruit de processus.

Support de révision préparé pour la rétrospective ; Gain de Kalman et propagation de variance.
"""
import math


def corriger(moyenne,variance,mesure,variance_mesure):
    if any(not math.isfinite(x) for x in (moyenne,variance,mesure,variance_mesure)) or variance<0 or variance_mesure<=0:
        raise ValueError("Variances valides et données finies requises.")
    gain=variance/(variance+variance_mesure)
    return moyenne+gain*(mesure-moyenne),(1-gain)*variance


def filtrer(mesures,variance_processus=0.0,variance_mesure=1.0,moyenne=0.0,variance=1.0):
    corriger(moyenne,variance,moyenne,variance_mesure)
    if not math.isfinite(variance_processus) or variance_processus<0:
        raise ValueError("Variance de processus non négative requise.")
    resultat=[]
    for mesure in mesures:
        variance+=variance_processus
        if mesure is not None:
            moyenne,variance=corriger(moyenne,variance,mesure,variance_mesure)
        resultat.append((moyenne,variance))
    return resultat


if __name__ == "__main__":
    print([(round(x,6),round(p,6)) for x,p in filtrer([1,1],0,1)])
