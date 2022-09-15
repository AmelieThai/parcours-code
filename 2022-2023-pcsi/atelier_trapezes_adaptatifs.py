"""Approcher une intégrale par trapèzes puis raffinement contrôlé.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def trapezes(f,a,b,n):
    if not isinstance(n,int) or n<=0 or not all(map(math.isfinite,(a,b))): raise ValueError("bornes finies et n positif requis")
    h=(b-a)/n
    return h*math.fsum((.5 if i in (0,n) else 1)*f(a+i*h) for i in range(n+1))


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            a,b=map(float,args[:2]); n=int(args[2]); print(f"{trapezes(lambda x:x*x,a,b,n):.6f}")

        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
