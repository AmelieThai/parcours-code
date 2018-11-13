"""Consigne : sommer les chiffres décimaux d'un entier, signe ignoré.
Exemple : somme_chiffres(-2034) == 9.
"""
def somme_chiffres(n):
    if isinstance(n,bool) or not isinstance(n,int): raise ValueError('Entier requis.')
    n=abs(n); total=0
    while n:
        n,chiffre=divmod(n,10); total+=chiffre
    return total


if __name__ == '__main__':
    print(somme_chiffres(-2034))
