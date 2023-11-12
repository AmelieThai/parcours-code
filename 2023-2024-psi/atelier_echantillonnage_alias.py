"""Échantillonner un cosinus puis identifier sa fréquence repliée.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def echantillonner(frequence,fe,n):
    if not all(map(math.isfinite,(frequence,fe))) or fe<=0 or frequence<0 or not isinstance(n,int) or not 0<=n<=10000: raise ValueError("fréquence positive, fe positif et taille bornée requis")
    return [math.cos(2*math.pi*frequence*k/fe) for k in range(n)]

def frequence_alias(frequence,fe):
    echantillonner(frequence,fe,0)
    return abs((frequence+fe/2)%fe-fe/2)


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            f,fe=map(float,args[:2]); print(" ".join(f"{v:.6f}" for v in echantillonner(f,fe,int(args[2]))))
        elif mode == "extension":
            f,fe=map(float,args); print(f"{frequence_alias(f,fe):.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
