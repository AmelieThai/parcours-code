"""Utiliser une substitution avant puis arrière.

Support pédagogique autonome : version de base puis extension.
"""
import math
import sys
def verifier(A,b):
    n=len(b)
    if not n or len(A)!=n or any(len(l)!=n for l in A) or not all(map(math.isfinite,b+[v for l in A for v in l])): raise ValueError("matrice carrée et données finies requises")
    if any(A[i][i]==0 for i in range(n)): raise ValueError("pivot nul")
    return n

def inferieur(A,b):
    n=verifier(A,b)
    if any(A[i][j]!=0 for i in range(n) for j in range(i+1,n)): raise ValueError("matrice non triangulaire inférieure")
    x=[0.0]*n
    for i in range(n): x[i]=(b[i]-math.fsum(A[i][j]*x[j] for j in range(i)))/A[i][i]
    return x

def superieur(A,b):
    n=verifier(A,b)
    if any(A[i][j]!=0 for i in range(n) for j in range(i)): raise ValueError("matrice non triangulaire supérieure")
    x=[0.0]*n
    for i in range(n-1,-1,-1): x[i]=(b[i]-math.fsum(A[i][j]*x[j] for j in range(i+1,n)))/A[i][i]
    return x


def main():
    try:
        mode, *args = sys.argv[1:]
        if mode == "base":
            A=[list(map(float,l.split(","))) for l in args[0].split(";")]; b=list(map(float,args[1].split(","))); print(" ".join(f"{v:.6f}" for v in inferieur(A,b)))
        elif mode == "extension":
            A=[list(map(float,l.split(","))) for l in args[0].split(";")]; b=list(map(float,args[1].split(","))); print(" ".join(f"{v:.6f}" for v in superieur(A,b)))
        else:
            raise ValueError("mode base ou extension requis")
    except (ValueError, TypeError, ZeroDivisionError, OverflowError, IndexError) as error:
        print("Erreur :", error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
