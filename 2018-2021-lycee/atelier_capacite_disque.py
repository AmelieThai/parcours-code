"""Consigne : compter les fichiers identiques tenant dans une capacité en octets.
Exemple : fichiers_possibles(1000,300) == 3. Capacité >= 0, taille > 0.
"""
def fichiers_possibles(capacite,taille):
    if any(isinstance(x,bool) or not isinstance(x,int) for x in (capacite,taille)) or capacite<0 or taille<=0:
        raise ValueError('Capacité entière non négative et taille entière positive requises.')
    return capacite//taille


if __name__ == '__main__':
    print(fichiers_possibles(1000,300))
