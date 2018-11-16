"""Consigne : sommer les chiffres décimaux d'un entier, signe ignoré.
Exemple : somme_chiffres(-2034) == 9.
"""
def somme_chiffres(n):
    if isinstance(n,bool) or not isinstance(n,int): raise ValueError('Entier requis.')
    n=abs(n); total=0
    while n:
        n,chiffre=divmod(n,10); total+=chiffre
    return total


def est_armstrong(n):
    """Un entier non négatif égale la somme de ses chiffres à la puissance de leur nombre."""
    somme_chiffres(n)
    if n<0: raise ValueError('Entier non négatif requis.')
    chiffres=[int(c) for c in str(n)]
    return n==sum(c**len(chiffres) for c in chiffres)


if __name__ == '__main__':
    print(somme_chiffres(-2034))
