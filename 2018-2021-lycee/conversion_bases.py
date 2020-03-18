"""Écrire un entier positif ou nul dans une base de 2 à 36.

Consigne : utiliser des divisions euclidiennes et lire les restes à l'envers.
Chiffres : 0-9 puis A-Z. Exemple : convertir(255, 16) == 'FF'.
"""


def convertir(entier, base):
    if isinstance(entier, bool) or not isinstance(entier, int) or entier < 0:
        raise ValueError("L'entier doit être positif ou nul.")
    if isinstance(base, bool) or not isinstance(base, int) or not 2 <= base <= 36:
        raise ValueError("La base doit être un entier compris entre 2 et 36.")
    if entier == 0:
        return "0"
    chiffres = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    resultat = []
    while entier:
        entier, reste = divmod(entier, base)
        resultat.append(chiffres[reste])
    return ''.join(reversed(resultat))


if __name__ == "__main__":
    print(convertir(255, 16), convertir(42, 2))
