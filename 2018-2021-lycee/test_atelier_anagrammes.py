import unittest
from atelier_anagrammes import signature

class AtelierTests(unittest.TestCase):

    def test_signature_reference(self):
        self.assertEqual(signature('Écouter !'), signature('coûteRÉ'))
        self.assertEqual(signature('Ab ba 123'), 'aabb')
if __name__ == '__main__':
    unittest.main()
