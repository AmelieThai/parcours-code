"""Ajouter un bruit gaussien reproductible puis mesurer un rapport signal-bruit.

Support de révision préparé pour la rétrospective ; Générateur local, énergie et décibels.
"""
import math
import random


def bruiter(signal,sigma=1.0,graine=42):
    signal=[float(x) for x in signal]
    if any(not math.isfinite(x) for x in signal) or not math.isfinite(sigma) or sigma < 0:
        raise ValueError("Signal fini et écart type non négatif requis.")
    rng=random.Random(graine)
    return [x+rng.gauss(0,sigma) for x in signal]


def rapport_signal_bruit(reference,mesure):
    reference,mesure=list(reference),list(mesure)
    if not reference or len(reference)!=len(mesure) or any(not math.isfinite(x) for x in reference+mesure):
        raise ValueError("Signaux finis, non vides et de même taille requis.")
    signal=sum(x*x for x in reference)
    bruit=sum((x-y)**2 for x,y in zip(reference,mesure))
    if bruit==0:
        return math.inf
    return 10*math.log10(signal/bruit) if signal else -math.inf


if __name__ == "__main__":
    print(round(rapport_signal_bruit([1,1],[2,1]),6))
