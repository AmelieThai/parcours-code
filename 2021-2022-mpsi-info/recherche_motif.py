"""Consigne : retrouver tous les indices de début d'un motif non vide.

Exemple : occurrences('aaaa','aa') donne [0,1,2].
L'algorithme naïf compare chaque position candidate ; coût O(n*m).
"""


def occurrences(texte,motif):
    if not isinstance(texte,str) or not isinstance(motif,str):
        raise TypeError("Les deux arguments doivent être des chaînes.")
    if not motif:
        raise ValueError("Le motif ne doit pas être vide.")
    indices=[]
    for debut in range(len(texte)-len(motif)+1):
        if all(texte[debut+j]==motif[j] for j in range(len(motif))):
            indices.append(debut)
    return indices


if __name__ == '__main__':
    print(occurrences('abracadabra','abra'))
