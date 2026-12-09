"""Intégration numérique par la méthode des trapèzes composites."""
import math


def trapezes(fonction, debut, fin, subdivisions=1000):
    """Approxime l'intégrale, y compris lorsque fin < debut."""
    if not isinstance(subdivisions, int) or isinstance(subdivisions, bool) or subdivisions < 1:
        raise ValueError("Le nombre de subdivisions doit être un entier positif.")
    if not math.isfinite(debut) or not math.isfinite(fin):
        raise ValueError("Les bornes doivent être finies.")
    pas = (fin - debut) / subdivisions
    if pas == 0:
        return 0.0
    valeurs = [0.5 * fonction(debut), 0.5 * fonction(fin)]
    valeurs.extend(fonction(debut + i * pas) for i in range(1, subdivisions))
    if not all(math.isfinite(v) for v in valeurs):
        raise ValueError("La fonction doit être finie aux points échantillonnés.")
    return pas * math.fsum(valeurs)


if __name__ == "__main__":
    print(trapezes(lambda x: x * x, 0, 1))  # proche de 1/3
