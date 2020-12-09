"""Lire une colonne numérique d'un fichier CSV UTF-8.

Consigne : utiliser DictReader, vérifier l'en-tête et signaler le numéro de
la ligne incorrecte. Les valeurs doivent être finies. Exemple de contenu :
valeur,unite puis 12.5,V ; lire_colonne(chemin) retourne [12.5].
"""
import csv
import math


def lire_colonne(chemin, colonne="valeur"):
    valeurs = []
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        if not lecteur.fieldnames or colonne not in lecteur.fieldnames:
            raise ValueError(f"Colonne absente : {colonne}.")
        for ligne in lecteur:
            try:
                valeur = float(ligne[colonne])
                if not math.isfinite(valeur):
                    raise ValueError("Valeur non finie")
            except (TypeError, ValueError) as erreur:
                raise ValueError(f"Valeur invalide à la ligne {lecteur.line_num}.") from erreur
            valeurs.append(valeur)
    return valeurs


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "mesures.csv"
        chemin.write_text("valeur,unite\n12.5,V\n8,V\n", encoding="utf-8")
        print(lire_colonne(chemin))
