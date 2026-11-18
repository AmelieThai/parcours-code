"""Mosaïque SVG reproductible, construite uniquement avec la stdlib."""

import random
import xml.etree.ElementTree as ET


def creer_mosaique(colonnes=8, lignes=6, taille=40, graine=42):
    """Crée une grille de diagonales en violet/cyan.

    Un générateur local rend le dessin reproductible sans modifier
    l'état aléatoire global. Chaque cellule possède sa couleur et
    l'une des deux diagonales possibles.
    """
    for valeur in (colonnes, lignes, taille):
        if isinstance(valeur, bool) or not isinstance(valeur, int) or valeur <= 0:
            raise ValueError("Les dimensions doivent être des entiers strictement positifs.")
    rng = random.Random(graine)
    largeur, hauteur = colonnes * taille, lignes * taille
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(largeur), height=str(hauteur),
                     viewBox=f"0 0 {largeur} {hauteur}", role="img", attrib={"aria-label": "Mosaïque générative violet et cyan"})
    ET.SubElement(svg, "title").text = "Mosaïque de diagonales"
    ET.SubElement(svg, "rect", x="0", y="0", width=str(largeur), height=str(hauteur), fill="#141224")
    groupe = ET.SubElement(svg, "g", attrib={"stroke-width": "3", "stroke-linecap": "round"})
    palette = ("#c4b5fd", "#67e8f9", "#a78bfa")
    marge = taille / 8
    for ligne in range(lignes):
        for colonne in range(colonnes):
            gauche, haut = colonne * taille + marge, ligne * taille + marge
            droite, bas = (colonne + 1) * taille - marge, (ligne + 1) * taille - marge
            couleur = rng.choice(palette)
            y1, y2 = (haut, bas) if rng.randrange(2) else (bas, haut)
            ET.SubElement(groupe, "line", x1=str(gauche), y1=str(y1), x2=str(droite), y2=str(y2), stroke=couleur)
    return ET.tostring(svg, encoding="unicode")


if __name__ == "__main__":
    print(creer_mosaique())
