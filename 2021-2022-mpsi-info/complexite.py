"""Comparer le nombre exact de comparaisons de deux recherches."""


def recherche_lineaire(sequence, cible):
    comparaisons = 0
    for indice, valeur in enumerate(sequence):
        comparaisons += 1
        if valeur == cible:
            return indice, comparaisons
    return -1, comparaisons


def recherche_dichotomique(sequence, cible):
    """Entrée triée ; compter une comparaison à trois voies par itération."""
    gauche, droite = 0, len(sequence) - 1
    comparaisons = 0
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        comparaisons += 1
        valeur = sequence[milieu]
        if valeur == cible:
            return milieu, comparaisons
        if valeur < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return -1, comparaisons


def experience(tailles=(16, 64, 256, 1024, 4096)):
    """Mesurer un coût déterministe, sans bruit de chronométrage.

    On cherche une valeur absente, supérieure au maximum. Chaque résultat
    est (taille, comparaisons linéaires, comparaisons dichotomiques).
    """
    mesures = []
    for taille in tailles:
        if isinstance(taille, bool) or not isinstance(taille, int) or taille < 0:
            raise ValueError("Chaque taille doit être un entier positif ou nul.")
        sequence = range(taille)
        _, lineaire = recherche_lineaire(sequence, taille)
        _, dichotomie = recherche_dichotomique(sequence, taille)
        mesures.append((taille, lineaire, dichotomie))
    return mesures


if __name__ == "__main__":
    print("taille | linéaire | dichotomie")
    for n, lineaire, dichotomie in experience():
        print(f"{n:6} | {lineaire:8} | {dichotomie:10}")
