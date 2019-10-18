"""Consigne : détecter une ligne gagnante X ou O sur une grille 3x3.
Exemple : gagnant([['X','X','X'],['','',''],['','','']]) == 'X'.
Une case vide vaut ''. La validité de l'historique des tours n'est pas étudiée.
"""
def _grille(grille):
    grille=[list(ligne) for ligne in grille]
    if len(grille)!=3 or any(len(ligne)!=3 for ligne in grille) or any(c not in ('X','O','') for ligne in grille for c in ligne):
        raise ValueError('Grille 3x3 de X, O ou chaînes vides requise.')
    return grille

def gagnant(grille):
    g=_grille(grille)
    lignes=g+[[g[i][j] for i in range(3)] for j in range(3)]+[[g[i][i] for i in range(3)],[g[i][2-i] for i in range(3)]]
    gagnants={ligne[0] for ligne in lignes if ligne[0] and len(set(ligne))==1}
    if len(gagnants)>1: raise ValueError('Deux gagnants simultanés.')
    return next(iter(gagnants)) if gagnants else None


def coups_gagnants(grille,joueur):
    if joueur not in ('X','O'): raise ValueError('Joueur X ou O requis.')
    g=_grille(grille)
    if gagnant(g) is not None: return []
    coups=[]
    for i in range(3):
        for j in range(3):
            if g[i][j]=='':
                g[i][j]=joueur
                if gagnant(g)==joueur: coups.append((i,j))
                g[i][j]=''
    return coups


if __name__ == '__main__':
    print(gagnant([['X','X','X'],['','',''],['','','']]))
