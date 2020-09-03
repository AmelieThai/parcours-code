"""Consigne : charger un fichier JSON UTF-8 dont la racine est un objet.
Exemple de fichier : {"nom":"Amélie"} ; lire_objet(chemin) retourne le dictionnaire.
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

def lire_objet(chemin):
    with open(chemin,encoding='utf-8') as fichier: objet=json.load(fichier)
    if not isinstance(objet,dict): raise ValueError('Objet JSON requis à la racine.')
    return objet


if __name__ == '__main__':
    with TemporaryDirectory() as dossier:
        chemin=Path(dossier)/'exemple.json'
        chemin.write_text('{"nom":"Amélie"}',encoding='utf-8')
        print(lire_objet(chemin))
