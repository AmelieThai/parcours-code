"""Calculer l’accélération angulaire linéarisée puis non linéaire.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def acceleration_lineaire(angle,longueur,g=9.81):
    if not all(map(math.isfinite,(angle,longueur,g))) or longueur<=0 or g<=0: raise ValueError("paramètres physiques finis positifs requis")
    return -g*angle/longueur

def acceleration_exacte(angle,longueur,g=9.81):
    acceleration_lineaire(angle,longueur,g)
    return -g*math.sin(angle)/longueur


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            theta,L=map(float,args); print(f"{acceleration_lineaire(theta,L):.6f}")
        elif mode == "extension":
            theta,L=map(float,args); print(f"{acceleration_exacte(theta,L):.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
