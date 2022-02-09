"""Exponentiation rapide : une récursion logarithmique, sans arbre dupliqué."""


def puissance(base, exposant):
    """Calculer base ** exposant pour un entier positif ou nul.

    Chaque appel divise l'exposant par deux : profondeur O(log exposant).
    La valeur du sous-problème est conservée, jamais calculée deux fois.
    """
    if isinstance(exposant, bool) or not isinstance(exposant, int):
        raise TypeError("L'exposant doit être un entier.")
    if exposant < 0:
        raise ValueError("L'exposant doit être positif ou nul.")
    if exposant == 0:
        return 1
    demi = puissance(base, exposant // 2)
    resultat = demi * demi
    return resultat * base if exposant % 2 else resultat


if __name__ == "__main__":
    print(puissance(3, 13))  # 1594323
