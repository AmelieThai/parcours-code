import unittest
from atelier_lecture_json import lire_objet
from atelier_lecture_json import charger_notes

class AtelierTests(unittest.TestCase):
    def test_objet_reference(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            p=Path(d)/'x.json'; p.write_text('{"nom":"Amélie"}',encoding='utf-8')
            self.assertEqual(lire_objet(p),{'nom':'Amélie'})
    def test_objet_schema_et_json_invalide(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            p=Path(d)/'x.json'
            for texte in ('[]','null','pas du JSON'):
                p.write_text(texte)
                with self.assertRaises(ValueError): lire_objet(p)

    def test_notes_reference(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            p=Path(d)/'x.json'; p.write_text('{"eleves":[{"nom":" Léa ","note":15}]}',encoding='utf-8')
            self.assertEqual(charger_notes(p),{'Léa':15})
    def test_notes_schema_invalide(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            p=Path(d)/'x.json'
            for texte in ('{}','{"eleves":[{"nom":"x","note":21}]}','{"eleves":[{"nom":"x","note":1},{"nom":"x","note":2}]}'):
                p.write_text(texte)
                with self.assertRaises(ValueError): charger_notes(p)

if __name__ == "__main__": unittest.main()
