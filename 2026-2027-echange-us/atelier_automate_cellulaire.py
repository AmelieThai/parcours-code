"""Calculer une génération d’automate élémentaire puis construire son historique.

Support de révision préparé pour la rétrospective ; Règles locales binaires et conditions périodiques.
"""
def pas(regle,cellules):
    cellules=list(cellules)
    if isinstance(regle,bool) or not isinstance(regle,int) or not 0<=regle<=255 or not cellules or any(x not in (0,1) for x in cellules):
        raise ValueError("Règle entre 0 et 255 et cellules binaires non vides requises.")
    n=len(cellules)
    return [(regle>>((cellules[(i-1)%n]<<2)|(cellules[i]<<1)|cellules[(i+1)%n]))&1 for i in range(n)]


def evoluer(regle,cellules,generations):
    cellules=list(cellules)
    pas(regle,cellules)
    if isinstance(generations,bool) or not isinstance(generations,int) or not 0<=generations<=1000:
        raise ValueError("Nombre de générations entre 0 et 1000 requis.")
    historique=[cellules]
    for _ in range(generations):
        historique.append(pas(regle,historique[-1]))
    return historique


if __name__ == "__main__":
    print(evoluer(90,[0,0,1,0,0],2))
