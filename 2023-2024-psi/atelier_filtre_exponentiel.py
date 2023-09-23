"""Lisser une série puis ajuster le filtre à des temps irréguliers.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def filtrer(valeurs,alpha):
    if not math.isfinite(alpha) or not 0<alpha<=1 or not all(map(math.isfinite,valeurs)): raise ValueError("alpha dans ]0,1] et valeurs finies requis")
    if not valeurs: return []
    sortie=[valeurs[0]]
    for x in valeurs[1:]: sortie.append(alpha*x+(1-alpha)*sortie[-1])
    return sortie

def filtrer_temps(valeurs,temps,tau):
    filtrer(valeurs,1)
    if len(valeurs)!=len(temps) or not math.isfinite(tau) or tau<=0 or not all(map(math.isfinite,temps)) or any(b<=a for a,b in zip(temps,temps[1:])): raise ValueError("temps croissants, tailles compatibles et tau positif requis")
    if not valeurs: return []
    sortie=[valeurs[0]]
    for x,a,b in zip(valeurs[1:],temps,temps[1:]):
        alpha=-math.expm1(-(b-a)/tau)
        sortie.append(alpha*x+(1-alpha)*sortie[-1])
    return sortie


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            alpha=float(args[0]); xs=list(map(float,args[1:])); print(" ".join(f"{v:.6f}" for v in filtrer(xs,alpha)))
        elif mode == "extension":
            xs=list(map(float,args[0].split(","))); ts=list(map(float,args[1].split(","))); print(" ".join(f"{v:.6f}" for v in filtrer_temps(xs,ts,float(args[2]))))
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
