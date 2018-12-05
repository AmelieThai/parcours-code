"""Construire une table de multiplication sous forme de triplets.

Consigne : pour chaque facteur de debut à fin inclus, produire
(nombre, facteur, produit). Exemple : table(3, 1, 2) == [(3, 1, 3), (3, 2, 6)].
"""


def table(nombre, debut=1, fin=10):
    if any(isinstance(n, bool) or not isinstance(n, int) for n in (nombre, debut, fin)):
        raise ValueError("Les paramètres doivent être entiers.")
    if debut > fin:
        raise ValueError("La borne de début doit précéder celle de fin.")
    return [(nombre, facteur, nombre * facteur) for facteur in range(debut, fin + 1)]


if __name__ == "__main__":
    for nombre, facteur, produit in table(7):
        print(f"{nombre} × {facteur} = {produit}")
