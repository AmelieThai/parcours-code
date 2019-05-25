"""Consigne : appliquer n/2 si n est pair, sinon 3n+1, pour n entier positif.
Exemple : etape(7) == 22. Cet exercice ne prouve pas la conjecture de Collatz.
"""
def etape(n):
    if isinstance(n,bool) or not isinstance(n,int) or n<=0: raise ValueError('Entier positif requis.')
    return n//2 if n%2==0 else 3*n+1


if __name__ == '__main__':
    print(etape(7))
