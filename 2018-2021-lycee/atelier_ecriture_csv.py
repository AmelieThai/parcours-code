"""Consigne : écrire des mesures finies dans un CSV UTF-8, colonnes index,valeur.
Exemple : ecrire_mesures(chemin,[2,4]) écrit deux lignes et retourne 2.
Les données sont validées avant l'ouverture du fichier de sortie.
"""
import csv
import math
from pathlib import Path
from tempfile import TemporaryDirectory

def ecrire_mesures(chemin,valeurs):
    valeurs=list(valeurs)
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in valeurs):
        raise ValueError('Mesures numériques finies requises.')
    with open(chemin,'w',encoding='utf-8',newline='') as fichier:
        ecrivain=csv.writer(fichier); ecrivain.writerow(['index','valeur'])
        for indice,valeur in enumerate(valeurs): ecrivain.writerow([indice,valeur])
    return len(valeurs)


if __name__ == '__main__':
    with TemporaryDirectory() as dossier:
        chemin=Path(dossier)/'mesures.csv'
        print(ecrire_mesures(chemin,[2,4]))
