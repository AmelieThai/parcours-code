"""Calculer l’énergie discrète puis sa moyenne quadratique.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def energie(valeurs):
    if not all(map(math.isfinite,valeurs)): raise ValueError("valeurs finies requises")
    return math.fsum(x*x for x in valeurs)

def rms(valeurs):
    if not valeurs: raise ValueError("signal non vide requis")
    return math.sqrt(energie(valeurs)/len(valeurs))


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            print(f"{energie(list(map(float,args))):.6f}")
        elif mode == "extension":
            print(f"{rms(list(map(float,args))):.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
