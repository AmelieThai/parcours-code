"""Consigne : décaler les lettres ASCII de n rangs, en conservant la casse.
Exemple : chiffrer('Az !',3) == 'Dc !'. Les autres caractères restent inchangés.
"""
def chiffrer(texte,decalage):
    if not isinstance(texte,str) or isinstance(decalage,bool) or not isinstance(decalage,int):
        raise ValueError('Texte et décalage entier requis.')
    sortie=[]
    for c in texte:
        origine=ord('A') if 'A'<=c<='Z' else ord('a') if 'a'<=c<='z' else None
        sortie.append(c if origine is None else chr(origine+(ord(c)-origine+decalage)%26))
    return ''.join(sortie)


if __name__ == '__main__':
    print(chiffrer('Az !',3))
