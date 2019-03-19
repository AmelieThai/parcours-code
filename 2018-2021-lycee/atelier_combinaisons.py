"""Consigne : calculer n! par multiplication, avec 0! = 1.
Exemple : factorielle(5) == 120 ; n doit être un entier non négatif.
"""
def _entier(n):
    if isinstance(n,bool) or not isinstance(n,int) or n<0: raise ValueError('Entier non négatif requis.')

def factorielle(n):
    _entier(n); resultat=1
    for k in range(2,n+1): resultat*=k
    return resultat


if __name__ == '__main__':
    print(factorielle(5))
