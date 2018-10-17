"""Consigne : appliquer un pourcentage entier de remise à un prix en centimes.
Exemple : appliquer(1000,20) == 800. L'arrondi au centime est au plus proche,
et une demi-unité est arrondie vers le haut.
"""
def appliquer(centimes,pourcentage):
    if isinstance(centimes,bool) or not isinstance(centimes,int) or centimes<0:
        raise ValueError('Montant entier non négatif requis.')
    if isinstance(pourcentage,bool) or not isinstance(pourcentage,int) or not 0<=pourcentage<=100:
        raise ValueError('Pourcentage entier de 0 à 100 requis.')
    return (centimes*(100-pourcentage)+50)//100


if __name__ == '__main__':
    print(appliquer(1000,20))
