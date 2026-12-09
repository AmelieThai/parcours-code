"""Exercice 6 : lire et valider un petit fichier texte."""

from pathlib import Path


def lire_mesures(chemin: str | Path) -> list[float]:
    """Lit un nombre décimal par ligne, en ignorant les lignes vides.

    Le point est le séparateur décimal. Un fichier vide donne []. Une ligne
    incorrecte produit une ValueError indiquant son numéro. Les erreurs de
    fichier (par exemple FileNotFoundError) sont laissées à l'appelant.
    """
    mesures = []
    with open(chemin, encoding="utf-8") as fichier:
        for numero, ligne in enumerate(fichier, start=1):
            texte = ligne.strip()
            if not texte:
                continue
            try:
                mesures.append(float(texte))
            except ValueError as erreur:
                raise ValueError(f"Nombre invalide à la ligne {numero}.") from erreur
    return mesures


if __name__ == "__main__":
    exemple = Path(__file__).with_name("mesures.txt")
    print(lire_mesures(exemple))
