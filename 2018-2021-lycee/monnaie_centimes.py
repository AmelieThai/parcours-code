"""Répartir une somme de centimes sans perdre de centime.

Consigne : distribuer quotient et reste ; les premières parts reçoivent un
centime supplémentaire. Exemple : repartir(100, 3) == [34, 33, 33].
"""


def repartir(centimes, personnes):
    if isinstance(centimes, bool) or not isinstance(centimes, int) or centimes < 0:
        raise ValueError("Le montant doit être un entier positif ou nul.")
    if isinstance(personnes, bool) or not isinstance(personnes, int) or personnes <= 0:
        raise ValueError("Le nombre de personnes doit être un entier positif.")
    quotient, reste = divmod(centimes, personnes)
    return [quotient + (indice < reste) for indice in range(personnes)]


if __name__ == "__main__":
    print(repartir(100, 3))
