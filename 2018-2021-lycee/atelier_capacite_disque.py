"""Consigne : compter les fichiers identiques tenant dans une capacité en octets.
Exemple : fichiers_possibles(1000,300) == 3. Capacité >= 0, taille > 0.
"""
def fichiers_possibles(capacite,taille):
    if any(isinstance(x,bool) or not isinstance(x,int) for x in (capacite,taille)) or capacite<0 or taille<=0:
        raise ValueError('Capacité entière non négative et taille entière positive requises.')
    return capacite//taille


def remplir(capacite,tailles):
    """Placer dans l'ordre jusqu'au premier fichier trop grand ; retourner (nombre,reste)."""
    fichiers_possibles(capacite,1)
    tailles=list(tailles)
    for taille in tailles: fichiers_possibles(0,taille)
    reste=capacite; nombre=0
    for taille in tailles:
        if taille>reste: break
        reste-=taille; nombre+=1
    return nombre,reste


if __name__ == '__main__':
    print(fichiers_possibles(1000,300))
