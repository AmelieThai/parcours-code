"""Affiner des trapèzes puis éliminer les premiers termes d’erreur.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def trapezes(f,a,b,n):
    if not isinstance(n,int) or n<=0 or not all(map(math.isfinite,(a,b))): raise ValueError("n positif et bornes finies requis")
    h=(b-a)/n
    return h*math.fsum((.5 if i in (0,n) else 1)*f(a+i*h) for i in range(n+1))

def romberg(f,a,b,niveaux=4):
    if not isinstance(niveaux,int) or not 1<=niveaux<=10: raise ValueError("1 à 10 niveaux requis")
    ancien=[trapezes(f,a,b,1)]
    for k in range(1,niveaux):
        ligne=[trapezes(f,a,b,2**k)]
        for j in range(1,k+1): ligne.append(ligne[j-1]+(ligne[j-1]-ancien[j-1])/(4**j-1))
        ancien=ligne
    return ancien[-1]


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            a,b=map(float,args[:2]); print(f"{trapezes(lambda x:x*x,a,b,int(args[2])):.6f}")
        elif mode == "extension":
            a,b=map(float,args[:2]); print(f"{romberg(lambda x:x*x,a,b,int(args[2])):.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
