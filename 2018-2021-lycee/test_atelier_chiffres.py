import unittest
from atelier_chiffres import somme_chiffres

class AtelierTests(unittest.TestCase):

    def test_somme_reference(self):
        self.assertEqual(somme_chiffres(-2034), 9)
if __name__ == '__main__':
    unittest.main()
