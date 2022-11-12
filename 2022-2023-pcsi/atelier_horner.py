"""Évaluer des coefficients puis leur dérivée en un passage.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def horner(coefficients,x):
    if not coefficients or not all(map(math.isfinite,[x]+list(coefficients))): raise ValueError("coefficients et x finis requis")
    valeur=0.0
    for c in coefficients: valeur=valeur*x+c
    return valeur

def horner_derivee(coefficients,x):
    horner(coefficients,x)
    valeur,derivee=0.0,0.0
    for c in coefficients: derivee=derivee*x+valeur; valeur=valeur*x+c
    return valeur,derivee


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            coeffs=list(map(float,args[0].split(","))); print(f"{horner(coeffs,float(args[1])):.6f}")
        elif mode == "extension":
            coeffs=list(map(float,args[0].split(","))); v,d=horner_derivee(coeffs,float(args[1])); print(f"valeur={v:.6f} derivee={d:.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
