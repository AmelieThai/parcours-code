import random
import unittest
import xml.etree.ElementTree as ET

from art_generatif import creer_mosaique


class ArtGeneratifTests(unittest.TestCase):
    def test_svg_valide_dimensions_et_nombres(self):
        racine = ET.fromstring(creer_mosaique(3, 2, 20))
        ns = {"s": "http://www.w3.org/2000/svg"}
        self.assertEqual(racine.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(racine.attrib["viewBox"], "0 0 60 40")
        self.assertEqual(len(racine.findall(".//s:line", ns)), 6)
        self.assertEqual(len(racine.findall("s:rect", ns)), 1)

    def test_coordonnees_dans_le_cadre(self):
        racine = ET.fromstring(creer_mosaique(5, 4, 16))
        for ligne in racine.findall(".//{http://www.w3.org/2000/svg}line"):
            for cle in ("x1", "x2"):
                self.assertGreater(float(ligne.attrib[cle]), 0)
                self.assertLess(float(ligne.attrib[cle]), 80)
            for cle in ("y1", "y2"):
                self.assertGreater(float(ligne.attrib[cle]), 0)
                self.assertLess(float(ligne.attrib[cle]), 64)

    def test_reproductibilite_sans_effet_global(self):
        etat = random.getstate()
        self.assertEqual(creer_mosaique(graine=3), creer_mosaique(graine=3))
        self.assertNotEqual(creer_mosaique(graine=3), creer_mosaique(graine=4))
        self.assertEqual(etat, random.getstate())

    def test_dimensions_invalides(self):
        for parametres in ({"colonnes": 0}, {"lignes": -1}, {"taille": 2.5}, {"lignes": True}):
            with self.assertRaises(ValueError):
                creer_mosaique(**parametres)


if __name__ == "__main__":
    unittest.main()
