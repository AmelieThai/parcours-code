"""Tirer un échantillon sans remise avec une graine reproductible.

Consigne : utiliser un générateur local pour ne pas perturber l'état global.
Le tirage porte sur les positions : des valeurs identiques restent possibles
si la population les contient. Exemple : len(echantillon(range(20), 5, 42)) == 5.
"""
import random


def echantillon(population, taille, graine=0):
    population = list(population)
    if isinstance(taille, bool) or not isinstance(taille, int) or not 0 <= taille <= len(population):
        raise ValueError("La taille doit être un entier entre zéro et celle de la population.")
    return random.Random(graine).sample(population, taille)


if __name__ == "__main__":
    print(echantillon(range(20), 5, 42))
