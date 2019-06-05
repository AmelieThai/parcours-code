"""Consigne : appliquer n/2 si n est pair, sinon 3n+1, pour n entier positif.
Exemple : etape(7) == 22. Cet exercice ne prouve pas la conjecture de Collatz.
"""
def etape(n):
    if isinstance(n,bool) or not isinstance(n,int) or n<=0: raise ValueError('Entier positif requis.')
    return n//2 if n%2==0 else 3*n+1


def trajectoire(n,max_etapes=1000):
    """Inclure le point de départ et 1 ; échouer si 1 n'est pas atteint à temps."""
    etape(n)
    if isinstance(max_etapes,bool) or not isinstance(max_etapes,int) or max_etapes<0:
        raise ValueError('Limite entière non négative requise.')
    termes=[n]
    for _ in range(max_etapes):
        if n==1: return termes
        n=etape(n); termes.append(n)
    if n==1: return termes
    raise RuntimeError('Limite atteinte avant le terme 1.')


if __name__ == '__main__':
    print(etape(7))
