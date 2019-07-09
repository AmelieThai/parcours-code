"""Consigne : construire la signature triée des lettres sans casse ni accents.
Exemple : signature('Écouter !') == signature('coûteRÉ'). Les chiffres sont ignorés.
"""
import unicodedata

def signature(texte):
    if not isinstance(texte,str): raise ValueError('Chaîne requise.')
    normalise=unicodedata.normalize('NFKD',texte.casefold())
    return ''.join(sorted(c for c in normalise if c.isalpha()))


def groupes(mots):
    """Retourner les groupes d'au moins deux mots, dans l'ordre d'apparition."""
    index={}
    for mot in mots: index.setdefault(signature(mot),[]).append(mot)
    return [groupe for groupe in index.values() if len(groupe)>1]


if __name__ == '__main__':
    print(signature('Écouter !'))
