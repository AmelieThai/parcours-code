"""Corriger une estimation scalaire puis filtrer une suite avec bruit de processus.

Support de révision préparé pour la rétrospective ; Gain de Kalman et propagation de variance.
"""
import math


def corriger(moyenne,variance,mesure,variance_mesure):
    if any(not math.isfinite(x) for x in (moyenne,variance,mesure,variance_mesure)) or variance<0 or variance_mesure<=0:
        raise ValueError("Variances valides et données finies requises.")
    gain=variance/(variance+variance_mesure)
    return moyenne+gain*(mesure-moyenne),(1-gain)*variance


if __name__ == "__main__":
    print(corriger(0,1,2,1))
