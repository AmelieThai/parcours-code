"""Intégrer un mouvement à accélération constante puis un oscillateur.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def verifier(dt,n,*valeurs):
    if not math.isfinite(dt) or dt<=0 or not isinstance(n,int) or n<0 or not all(map(math.isfinite,valeurs)): raise ValueError("pas positif, n entier et valeurs finies requis")
def constante(x,v,a,dt,n):
    verifier(dt,n,x,v,a)
    for _ in range(n): x+=v*dt+.5*a*dt*dt; v+=a*dt
    return x,v


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            x,v,a,dt=map(float,args[:4]); x,v=constante(x,v,a,dt,int(args[4])); print(f"x={x:.6f} v={v:.6f}")

        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
