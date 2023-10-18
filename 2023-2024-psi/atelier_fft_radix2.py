"""Décomposer une transformée discrète puis construire son inverse.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
import cmath

def fft(valeurs):
    n=len(valeurs)
    if n==0 or n&(n-1) or any(not math.isfinite(complex(x).real) or not math.isfinite(complex(x).imag) for x in valeurs): raise ValueError("taille puissance de deux et valeurs finies requises")
    if n==1: return [complex(valeurs[0])]
    pairs,impairs=fft(valeurs[::2]),fft(valeurs[1::2])
    facteurs=[cmath.exp(-2j*math.pi*k/n)*impairs[k] for k in range(n//2)]
    return [pairs[k]+facteurs[k] for k in range(n//2)]+[pairs[k]-facteurs[k] for k in range(n//2)]

def montrer(z):
    r=0.0 if abs(z.real)<1e-10 else z.real; i=0.0 if abs(z.imag)<1e-10 else z.imag
    return f"{r:.6f},{i:.6f}"

def inverse(spectre):
    return [z.conjugate()/len(spectre) for z in fft([complex(v).conjugate() for v in spectre])]


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            xs=[complex(s) for s in args]; print(" ".join(montrer(z) for z in fft(xs)))
        elif mode == "extension":
            xs=[complex(s) for s in args]; print(" ".join(montrer(z) for z in inverse(xs)))
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
