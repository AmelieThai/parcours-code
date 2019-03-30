"""Consigne : calculer n! par multiplication, avec 0! = 1.
Exemple : factorielle(5) == 120 ; n doit être un entier non négatif.
"""
def _entier(n):
    if isinstance(n,bool) or not isinstance(n,int) or n<0: raise ValueError('Entier non négatif requis.')

def factorielle(n):
    _entier(n); resultat=1
    for k in range(2,n+1): resultat*=k
    return resultat


def choisir(n,k):
    """Compter les sous-ensembles de taille k, avec 0 <= k <= n."""
    _entier(n); _entier(k)
    if k>n: raise ValueError('k doit être inférieur ou égal à n.')
    k=min(k,n-k); resultat=1
    for i in range(1,k+1): resultat=resultat*(n-k+i)//i
    return resultat


if __name__ == '__main__':
    print(factorielle(5))
