"""Approcher une racine avec deux points puis sécuriser un encadrement.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def secante(f,x0,x1,tolerance=1e-10):
    if not all(map(math.isfinite,(x0,x1))): raise ValueError("points finis requis")
    for _ in range(100):
        f0,f1=f(x0),f(x1)
        if abs(f1)<=tolerance: return x1
        if f1==f0: raise ValueError("sécante horizontale")
        x0,x1=x1,x1-f1*(x1-x0)/(f1-f0)
        if not math.isfinite(x1): raise ValueError("itération divergente")
    raise ValueError("convergence non atteinte")

def secante_bornee(f,a,b,tolerance=1e-10):
    if not all(map(math.isfinite,(a,b))) or a>=b or f(a)*f(b)>0: raise ValueError("encadrement ordonné requis")
    for _ in range(100):
        fa,fb=f(a),f(b)
        if abs(fa)<=tolerance: return a
        if abs(fb)<=tolerance: return b
        x=(a*fb-b*fa)/(fb-fa)
        if not a+.1*(b-a)<x<b-.1*(b-a): x=(a+b)/2
        fx=f(x)
        if abs(fx)<=tolerance or b-a<=tolerance: return x
        if (fa>0)==(fx>0): a=x
        else: b=x
    raise ValueError("convergence non atteinte")


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            x0,x1=map(float,args); print(f"{secante(lambda x:x*x-2,x0,x1):.6f}")
        elif mode == "extension":
            a,b=map(float,args); print(f"{secante_bornee(lambda x:x*x-2,a,b):.6f}")
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
