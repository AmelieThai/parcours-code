"""Chercher une valeur dans une séquence triée en O(log n)."""


def chercher_premiere(sequence, cible):
    """Retourner le premier indice de cible, ou -1 si elle est absente.

    Précondition : sequence est triée par ordre croissant. La vérifier à
    chaque appel coûterait O(n), donc ce contrat appartient à l'appelant.
    L'intervalle de recherche est [gauche, droite[, borne droite exclue.
    """
    gauche, droite = 0, len(sequence)
    while gauche < droite:
        milieu = (gauche + droite) // 2
        if sequence[milieu] < cible:
            gauche = milieu + 1
        else:
            droite = milieu
    if gauche < len(sequence) and sequence[gauche] == cible:
        return gauche
    return -1


if __name__ == "__main__":
    print(chercher_premiere([2, 4, 4, 8, 12], 4))  # 1
