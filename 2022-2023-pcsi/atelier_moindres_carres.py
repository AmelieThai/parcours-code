"""Déterminer une pente et une ordonnée à l’origine par moindres carrés.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def ajuster(x,y):
    if len(x)!=len(y) or len(x)<2 or not all(map(math.isfinite,x+y)): raise ValueError("données finies et tailles compatibles requises")
    mx,my=math.fsum(x)/len(x),math.fsum(y)/len(y)
    variance=math.fsum((t-mx)**2 for t in x)
    if variance==0: raise ValueError("abscisses distinctes requises")
    a=math.fsum((t-mx)*(v-my) for t,v in zip(x,y))/variance
    return a,my-a*mx


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            x,y=[list(map(float,s.split(","))) for s in args]; a,b=ajuster(x,y); print(f"a={a:.6f} b={b:.6f}")

        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
