"""Encadrer une racine positive puis étendre aux réels négatifs admissibles.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def racine_positive(x,n):
    if not math.isfinite(x) or not 0<=x<=1e12 or not isinstance(n,int) or not 1<=n<=20: raise ValueError("x dans [0,1e12] et n entier de 1 à 20 requis")
    if x==0: return 0.0
    bas,haut=0.0,max(1.0,x)
    for _ in range(200):
        milieu=(bas+haut)/2
        if milieu**n>x: haut=milieu
        else: bas=milieu
        if haut-bas<=1e-12*max(1,milieu): break
    return (bas+haut)/2

def racine_signee(x,n):
    if not isinstance(n,int) or n<=0: raise ValueError("ordre positif entier requis")
    if x<0:
        if n%2==0: raise ValueError("racine réelle négative impossible pour un ordre pair")
        return -racine_positive(-x,n)
    return racine_positive(x,n)


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            print(f"{racine_positive(float(args[0]),int(args[1])):.6f}")
        elif mode == "extension":
            print(f"{racine_signee(float(args[0]),int(args[1])):.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
