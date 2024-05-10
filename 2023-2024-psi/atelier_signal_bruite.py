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


if __name__ == "__main__":
    print(bruiter([1,2],0))
