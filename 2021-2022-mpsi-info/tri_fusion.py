"""Découper, trier récursivement, puis fusionner deux listes triées."""


def fusionner(gauche, droite):
    """Créer une liste triée en O(len(gauche) + len(droite))."""
    resultat = []
    i = j = 0
    while i < len(gauche) and j < len(droite):
        if gauche[i] <= droite[j]:
            resultat.append(gauche[i])
            i += 1
        else:
            resultat.append(droite[j])
            j += 1
    resultat.extend(gauche[i:])
    resultat.extend(droite[j:])
    return resultat


def trier(sequence):
    """Trier sans modifier l'entrée, en O(n log n), mémoire auxiliaire O(n)."""
    if len(sequence) <= 1:
        return list(sequence)
    milieu = len(sequence) // 2
    return fusionner(trier(sequence[:milieu]), trier(sequence[milieu:]))


if __name__ == "__main__":
    print(trier([7, -2, 4, 4, 1]))
