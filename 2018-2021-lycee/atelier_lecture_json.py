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


def charger_notes(chemin):
    """Schéma : {'eleves':[{'nom':str non vide,'note':nombre de 0 à 20},...]} ."""
    import math
    objet=lire_objet(chemin)
    if not isinstance(objet.get('eleves'),list): raise ValueError('Liste eleves requise.')
    notes={}
    for eleve in objet['eleves']:
        if not isinstance(eleve,dict) or not isinstance(eleve.get('nom'),str) or not eleve['nom'].strip():
            raise ValueError('Nom non vide requis.')
        nom=eleve['nom'].strip(); note=eleve.get('note')
        if nom in notes or isinstance(note,bool) or not isinstance(note,(int,float)) or not math.isfinite(note) or not 0<=note<=20:
            raise ValueError('Nom unique et note finie de 0 à 20 requis.')
        notes[nom]=note
    return notes


if __name__ == '__main__':
    with TemporaryDirectory() as dossier:
        chemin=Path(dossier)/'exemple.json'
        chemin.write_text('{"nom":"Amélie"}',encoding='utf-8')
        print(lire_objet(chemin))
