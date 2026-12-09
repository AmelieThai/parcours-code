"""Exercice 5 : calculer un résumé statistique élémentaire."""


def resume(valeurs: list[float]) -> dict:
    """Renvoie effectif, minimum, maximum, moyenne et médiane.

    Une liste vide est refusée. Les valeurs doivent être des nombres réels
    finis. Aucun arrondi n'est imposé et la liste initiale est préservée.
    """
    if not valeurs:
        raise ValueError("Il faut au moins une valeur.")
    valeurs_triees = sorted(valeurs)
    effectif = len(valeurs_triees)
    milieu = effectif // 2
    if effectif % 2 == 1:
        mediane = valeurs_triees[milieu]
    else:
        mediane = (valeurs_triees[milieu - 1] + valeurs_triees[milieu]) / 2
    return {
        "effectif": effectif,
        "minimum": valeurs_triees[0],
        "maximum": valeurs_triees[-1],
        "moyenne": sum(valeurs_triees) / effectif,
        "mediane": mediane,
    }


if __name__ == "__main__":
    print(resume([12, 4, 8, 16]))
