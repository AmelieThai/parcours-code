"""Consigne : encoder une chaîne par groupes (caractère, répétitions).
Exemple : encoder('aaabb') == [('a',3),('b',2)]. Aucun gain de taille n'est garanti.
"""
def encoder(texte):
    if not isinstance(texte,str): raise ValueError('Chaîne requise.')
    groupes=[]
    for caractere in texte:
        if groupes and groupes[-1][0]==caractere:
            c,n=groupes[-1]; groupes[-1]=(c,n+1)
        else: groupes.append((caractere,1))
    return groupes


if __name__ == '__main__':
    print(encoder('aaabb'))
