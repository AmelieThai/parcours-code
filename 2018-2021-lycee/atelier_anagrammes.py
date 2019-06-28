"""Consigne : construire la signature triée des lettres sans casse ni accents.
Exemple : signature('Écouter !') == signature('coûteRÉ'). Les chiffres sont ignorés.
"""
import unicodedata

def signature(texte):
    if not isinstance(texte,str): raise ValueError('Chaîne requise.')
    normalise=unicodedata.normalize('NFKD',texte.casefold())
    return ''.join(sorted(c for c in normalise if c.isalpha()))


if __name__ == '__main__':
    print(signature('Écouter !'))
