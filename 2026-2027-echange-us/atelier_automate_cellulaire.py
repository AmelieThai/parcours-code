"""Calculer une génération d’automate élémentaire puis construire son historique.

Support de révision préparé pour la rétrospective ; Règles locales binaires et conditions périodiques.
"""
def pas(regle,cellules):
    cellules=list(cellules)
    if isinstance(regle,bool) or not isinstance(regle,int) or not 0<=regle<=255 or not cellules or any(x not in (0,1) for x in cellules):
        raise ValueError("Règle entre 0 et 255 et cellules binaires non vides requises.")
    n=len(cellules)
    return [(regle>>((cellules[(i-1)%n]<<2)|(cellules[i]<<1)|cellules[(i+1)%n]))&1 for i in range(n)]


if __name__ == "__main__":
    print(pas(90,[0,0,1,0,0]))
