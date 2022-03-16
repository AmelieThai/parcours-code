"""Consigne : minimiser le nombre de pièces pour atteindre une somme entière.

Exemple : minimum_pieces([1,3,4],6) vaut 2, contrairement au glouton 4+1+1.
Retourner None si la somme est impossible. Chaque valeur est disponible à l'infini.
"""


def minimum_pieces(pieces,somme):
    if isinstance(somme,bool) or not isinstance(somme,int) or somme < 0:
        raise ValueError("La somme doit être un entier positif ou nul.")
    valeurs=list(pieces)
    if any(isinstance(p,bool) or not isinstance(p,int) or p <= 0 for p in valeurs):
        raise ValueError("Chaque pièce doit être un entier strictement positif.")
    inf=somme+1
    cout=[0]+[inf]*somme
    for montant in range(1,somme+1):
        for piece in valeurs:
            if piece <= montant:
                cout[montant]=min(cout[montant],cout[montant-piece]+1)
    return None if cout[somme]==inf else cout[somme]


if __name__ == '__main__':
    print(minimum_pieces([1,3,4],6))
