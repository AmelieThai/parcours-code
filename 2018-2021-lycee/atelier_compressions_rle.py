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


def decoder(groupes,max_taille=1000000):
    """Décoder sans dépasser une limite explicite de caractères."""
    if isinstance(max_taille,bool) or not isinstance(max_taille,int) or max_taille<0:
        raise ValueError('Limite entière non négative requise.')
    fragments=[]; total=0
    for caractere,nombre in groupes:
        if not isinstance(caractere,str) or len(caractere)!=1 or isinstance(nombre,bool) or not isinstance(nombre,int) or nombre<=0:
            raise ValueError('Un caractère et un compte entier positif sont requis.')
        total+=nombre
        if total>max_taille: raise ValueError('Taille décompressée supérieure à la limite.')
        fragments.append(caractere*nombre)
    return ''.join(fragments)


if __name__ == '__main__':
    print(encoder('aaabb'))
