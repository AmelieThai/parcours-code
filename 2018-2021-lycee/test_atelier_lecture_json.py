import unittest
from atelier_lecture_json import lire_objet

class AtelierTests(unittest.TestCase):

    def test_objet_reference(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            p = Path(d) / 'x.json'
            p.write_text('{"nom":"Amélie"}', encoding='utf-8')
            self.assertEqual(lire_objet(p), {'nom': 'Amélie'})
if __name__ == '__main__':
    unittest.main()
