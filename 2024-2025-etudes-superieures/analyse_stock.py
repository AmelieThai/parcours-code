"""Consigne : calculer un seuil de réapprovisionnement déterministe.

Exemple : reapprovisionnement(4, 2.5, 3, 2) donne un seuil de 10,
et 6 unités à commander pour atteindre ce seuil. Modèle simplifié sans
demande aléatoire ni taille de lot, à distinguer d'une optimisation réelle.
"""
import math


def reapprovisionnement(stock, consommation_jour, delai_jours, securite=0):
    for valeur in (stock, delai_jours, securite):
        if isinstance(valeur, bool) or not isinstance(valeur, int) or valeur < 0:
            raise ValueError("Stock, délai et sécurité doivent être des entiers non négatifs.")
    if not math.isfinite(consommation_jour) or consommation_jour < 0:
        raise ValueError("La consommation doit être finie et non négative.")
    demande = consommation_jour * delai_jours + securite
    if not math.isfinite(demande):
        raise ValueError("La demande dépasse la plage numérique.")
    seuil = math.ceil(demande)
    return {"seuil": seuil, "a_commander": max(0, seuil - stock)}


if __name__ == "__main__":
    print(reapprovisionnement(4, 2.5, 3, 2))
