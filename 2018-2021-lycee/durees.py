"""Décomposer une durée entière en heures, minutes et secondes.

Consigne : utiliser quotient et reste, sans limiter le nombre d'heures à 24.
Exemple : decomposer(3661) == (1, 1, 1).
"""


def decomposer(secondes):
    if isinstance(secondes, bool) or not isinstance(secondes, int) or secondes < 0:
        raise ValueError("La durée doit être un entier positif ou nul.")
    heures, reste = divmod(secondes, 3600)
    minutes, secondes = divmod(reste, 60)
    return heures, minutes, secondes


def recomposer(heures, minutes, secondes):
    for valeur in (heures, minutes, secondes):
        if isinstance(valeur, bool) or not isinstance(valeur, int) or valeur < 0:
            raise ValueError("Les composantes doivent être des entiers positifs ou nuls.")
    if minutes >= 60 or secondes >= 60:
        raise ValueError("Minutes et secondes doivent être inférieures à 60.")
    return heures * 3600 + minutes * 60 + secondes


if __name__ == "__main__":
    print(decomposer(90061))
