"""Consigne : parcourir en profondeur un graphe orienté depuis un sommet.

Exemple : profondeur({'A':['B','C'],'B':['D']},'A') donne A,B,D,C.
Les voisins sont lus dans leur ordre de liste. Les clés des sommets sont hachables.
"""


def profondeur(graphe,depart):
    sommets=set(graphe)
    for voisins in graphe.values(): sommets.update(voisins)
    if depart not in sommets:
        raise ValueError("Le départ doit appartenir au graphe.")
    pile=[depart]
    vus=set()
    ordre=[]
    while pile:
        sommet=pile.pop()
        if sommet in vus:
            continue
        vus.add(sommet)
        ordre.append(sommet)
        pile.extend(reversed(graphe.get(sommet,[])))
    return ordre


if __name__ == '__main__':
    print(profondeur({'A':['B','C'],'B':['D'],'D':['A']},'A'))
