"""Exercice 4 : programmer une recherche séquentielle."""


def premier_indice(valeurs: list, cible) -> int:
    """Renvoie le premier indice de cible, ou -1 si elle est absente.

    La fonction n'utilise ni list.index ni l'opérateur d'appartenance `in`.
    """
    for indice, valeur in enumerate(valeurs):
        if valeur == cible:
            return indice
    return -1


if __name__ == "__main__":
    print(premier_indice([4, 9, 2, 9], 9))
    print(premier_indice([4, 9, 2, 9], 7))
