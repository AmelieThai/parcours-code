"""Consigne : représenter des ensembles disjoints par union-find.

Exemple : avec 4 éléments, unir(0,1), puis unir(1,2) laisse 2
composantes. Compression de chemin et union par rang sont utilisées.
"""


class EnsemblesDisjoints:
    def __init__(self, taille):
        if isinstance(taille, bool) or not isinstance(taille, int) or taille < 0:
            raise ValueError("La taille doit être un entier non négatif.")
        self.parents = list(range(taille))
        self.rangs = [0] * taille
        self.composantes = taille

    def trouver(self, element):
        if isinstance(element, bool) or not isinstance(element, int) or not 0 <= element < len(self.parents):
            raise ValueError("Indice d'élément hors de l'ensemble.")
        racine = element
        while self.parents[racine] != racine:
            racine = self.parents[racine]
        while self.parents[element] != element:
            suivant = self.parents[element]
            self.parents[element] = racine
            element = suivant
        return racine

    def unir(self, a, b):
        ra, rb = self.trouver(a), self.trouver(b)
        if ra == rb:
            return False
        if self.rangs[ra] < self.rangs[rb]:
            ra, rb = rb, ra
        self.parents[rb] = ra
        if self.rangs[ra] == self.rangs[rb]:
            self.rangs[ra] += 1
        self.composantes -= 1
        return True


if __name__ == "__main__":
    ensembles = EnsemblesDisjoints(4)
    ensembles.unir(0, 1)
    ensembles.unir(1, 2)
    print("Composantes :", ensembles.composantes)
